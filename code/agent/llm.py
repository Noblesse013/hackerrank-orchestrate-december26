"""Minimal OpenRouter (OpenAI-compatible) client with disk cache and usage ledger.

* No third-party dependencies (urllib only).
* Every response is cached under code/cache/llm/<sha>.json keyed on (model, messages),
  so re-running the pipeline or the evaluator costs nothing and is reproducible.
* Every *live* call is appended to code/cache/usage.jsonl (model, tokens, cost) and
  each cached hit is counted separately; evaluation/usage_report.md is built from it.
* Free models are flaky (429/5xx). We retry with backoff over a list of models and
  return None if nothing answers; callers always have a deterministic fallback.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import re
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

CODE = Path(__file__).resolve().parents[1]
CACHE = CODE / "cache" / "llm"
LEDGER = CODE / "cache" / "usage.jsonl"
API = "https://openrouter.ai/api/v1/chat/completions"
_lock = threading.Lock()
_dead: set = set()
_session = {"live_calls": 0, "cache_hits": 0, "failures": 0, "quota_exhausted": False}


def _load_env():
    for p in (CODE / ".env", CODE.parent / ".env"):
        if p.exists():
            for line in p.read_text(encoding="utf-8").splitlines():
                line = line.strip()
                if line and not line.startswith("#") and "=" in line:
                    k, v = line.split("=", 1)
                    os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


_load_env()

DEFAULT_TEXT = "nvidia/nemotron-3.5-super-vl:free"
DEFAULT_VISION = "nvidia/nemotron-3.5-super-vl:free"
FALLBACK_MODELS = ["nvidia/nemotron-3-ultra-550b-a55b:free", "google/gemma-4-31b-it:free",
                   "google/gemma-4-26b-a4b-it:free"]


def _free_only(models: list[str]) -> list[str]:
    """Only ever call free OpenRouter models (the run must cost $0)."""
    out = []
    for m in models:
        if m and m.endswith(":free") and m not in out:
            out.append(m)
    return out


def text_models() -> list[str]:
    first = os.environ.get("OPENROUTER_MODEL") or DEFAULT_TEXT
    return _free_only([first, DEFAULT_TEXT] + FALLBACK_MODELS)


def vision_models() -> list[str]:
    first = os.environ.get("OPENROUTER_VISION_MODEL") or DEFAULT_VISION
    return _free_only([first, DEFAULT_VISION, "google/gemma-4-31b-it:free",
                       "google/gemma-4-26b-a4b-it:free"])


def enabled() -> bool:
    return bool(os.environ.get("OPENROUTER_API_KEY")) and os.environ.get("LLM_DISABLED", "0") != "1"


def session_stats() -> dict:
    return dict(_session)


def image_part(path: str | Path, mime: str = "image/jpeg") -> dict:
    data = base64.b64encode(Path(path).read_bytes()).decode()
    return {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{data}"}}


def _key(model_family: str, messages: list, extra: dict) -> str:
    blob = json.dumps({"m": model_family, "msg": messages, "x": extra}, sort_keys=True, ensure_ascii=False)
    return hashlib.sha256(blob.encode()).hexdigest()[:32]


def _ledger(entry: dict):
    LEDGER.parent.mkdir(parents=True, exist_ok=True)
    with _lock, open(LEDGER, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry) + "\n")


def chat(messages: list, *, purpose: str, vision: bool = False, max_tokens: int = 4000,
         temperature: float = 0.0, json_mode: bool = True, run_id: str = "",
         think: bool = False) -> dict | None:
    """Return {"text", "json", "model", "usage", "cached"} or None if unavailable."""
    models = vision_models() if vision else text_models()
    family = "vision" if vision else "text"
    key = _key(family, messages, {"max_tokens": max_tokens, "t": temperature, "purpose": purpose, "think": think})
    cpath = CACHE / f"{key}.json"
    if cpath.exists():
        rec = json.loads(cpath.read_text(encoding="utf-8"))
        rec["cached"] = True
        _session["cache_hits"] += 1
        _ledger({"ts": time.time(), "run_id": run_id, "purpose": purpose, "model": rec["model"],
                 "cached": True, "prompt_tokens": rec["usage"].get("prompt_tokens", 0),
                 "completion_tokens": rec["usage"].get("completion_tokens", 0), "cost": 0.0})
        return rec
    if not enabled() or _session["quota_exhausted"]:
        return None
    apikey = os.environ["OPENROUTER_API_KEY"]
    timeout = float(os.environ.get("LLM_TIMEOUT_S", "180"))
    for model in models:
        if model in _dead:
            continue
        for attempt in range(3):
            body = {"model": model, "messages": messages, "max_tokens": max_tokens,
                    "temperature": temperature,
                    # hidden reasoning off (or low) so the visible JSON is not truncated
                    "reasoning": ({"effort": os.environ.get("LLM_REASONING_EFFORT", "low")} if think
                                  else {"enabled": False})}
            req = urllib.request.Request(API, data=json.dumps(body).encode(), headers={
                "Authorization": f"Bearer {apikey}", "Content-Type": "application/json",
                "X-Title": "campaign-budget-agent"})
            try:
                t0 = time.time()
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    d = json.load(r)
                if "choices" not in d:
                    raise RuntimeError(str(d)[:300])
                text = d["choices"][0]["message"].get("content") or ""
                usage = d.get("usage") or {}
                rec = {"model": d.get("model", model), "text": text, "usage": usage,
                       "latency_s": round(time.time() - t0, 2), "purpose": purpose}
                rec["json"] = extract_json(text) if json_mode else None
                if json_mode and rec["json"] is None:
                    _session["failures"] += 1
                    _ledger({"ts": time.time(), "run_id": run_id, "purpose": purpose, "model": model,
                             "cached": False, "error": "unparseable json",
                             "prompt_tokens": usage.get("prompt_tokens", 0),
                             "completion_tokens": usage.get("completion_tokens", 0),
                             "cost": usage.get("cost", 0) or 0})
                    break  # try next model
                CACHE.mkdir(parents=True, exist_ok=True)
                cpath.write_text(json.dumps(rec, ensure_ascii=False), encoding="utf-8")
                _session["live_calls"] += 1
                _ledger({"ts": time.time(), "run_id": run_id, "purpose": purpose, "model": rec["model"],
                         "cached": False, "prompt_tokens": usage.get("prompt_tokens", 0),
                         "completion_tokens": usage.get("completion_tokens", 0),
                         "reasoning_tokens": (usage.get("completion_tokens_details") or {}).get("reasoning_tokens", 0),
                         "cost": usage.get("cost", 0) or 0})
                rec["cached"] = False
                return rec
            except urllib.error.HTTPError as e:
                msg = e.read()[:400].decode(errors="replace")
                _session["failures"] += 1
                if e.code == 429 and "free-models-per-day" in msg:
                    _session["quota_exhausted"] = True
                    return None
                if e.code in (429, 500, 502, 503, 504):
                    time.sleep(min(30, 4 * (attempt + 1)))
                    continue
                if e.code in (400, 404):
                    _dead.add(model)
                break  # 4xx other than 429: model unusable, try next
            except Exception:  # timeouts, connection resets
                _session["failures"] += 1
                time.sleep(3)
                continue
    return None


def extract_json(text: str):
    if not text:
        return None
    text = re.sub(r"<think>.*?</think>", "", text, flags=re.S)
    m = re.search(r"```(?:json)?\s*(.*?)```", text, flags=re.S)
    cand = m.group(1) if m else text
    for opener, closer in (("{", "}"), ("[", "]")):
        i, j = cand.find(opener), cand.rfind(closer)
        if i != -1 and j > i:
            try:
                return json.loads(cand[i:j + 1])
            except json.JSONDecodeError:
                continue
    return None
