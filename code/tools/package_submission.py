"""Prepare HackerRank Orchestrate (December 2026) submission artifacts.

Run from the repository root (stdlib only):

    python code/tools/package_submission.py check
        Validate output.csv (read-only) and the code.zip prerequisites.

    python code/tools/package_submission.py code [--dry-run]
        Stage code/ into submission-stage/ and build code.zip (files at the
        archive root). --dry-run lists what would be included and the total
        size without writing anything.

    python code/tools/package_submission.py transcript [--session ID ...]
            [--redact] [--dry-run]
        Run LAST, after closing the coding-agent sessions. Stages Claude Code
        session JSONL (+ subagent/tool-result files) into
        agent-trace/claude-code/, scans for secrets, builds agent-trace.zip and
        then chat_transcript.zip (log.txt + agent-trace.zip at its root).
        Refuses if a secret pattern is found unless --redact is given, in which
        case matches are replaced in the staged copies only (record the
        redaction in log.txt yourself).

This script never edits output.csv, log.txt, dataset/ or the original traces.
"""
from __future__ import annotations

import argparse
import csv
import io
import json
import os
import re
import shutil
import sys
import time
import zipfile
from pathlib import Path

ROOT = Path.cwd()
CODE = ROOT / "code"
STAGE = ROOT / "submission-stage"
OUTPUT_CSV = ROOT / "output.csv"
REQUESTS_CSV = ROOT / "dataset" / "marketing_requests.csv"
LOG_TXT = ROOT / "log.txt"
TRACE_STAGE = ROOT / "agent-trace"
CLAUDE_PROJECTS = Path(os.environ.get("USERPROFILE", str(Path.home()))) / ".claude" / "projects"

EXPECTED_HEADER = [
    "case_id", "allocations_json", "unallocated_budget_usd", "decision_metrics_json",
    "creative_recommendations_json", "comparisons_json", "evidence_refs_json", "rationale",
]
JSON_COLS = [c for c in EXPECTED_HEADER if c.endswith("_json")]

# Real-key shapes only (long bodies), so that mentions of a prefix in docs or
# chat do not trigger false positives.
SECRET_PATTERNS = [
    ("openrouter_key", re.compile(r"sk-or-v1-[0-9a-fA-F]{20,}")),
    ("openrouter_key_generic", re.compile(r"sk-or-[A-Za-z0-9_\-]{30,}")),
    ("anthropic_key", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    ("openai_style_key", re.compile(r"\bsk-(?:proj-)?[A-Za-z0-9]{32,}")),
    ("github_token", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}")),
    ("aws_access_key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("google_api_key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("private_key", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("bearer_token", re.compile(r"Bearer\s+[A-Za-z0-9_\-\.]{30,}")),
]

EXCLUDED_DIR_NAMES = {"__pycache__", ".venv", "venv", "node_modules", ".git", ".idea", ".vscode", ".pytest_cache", ".mypy_cache"}


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, msg: str) -> None:
        self.errors.append(msg)
        print(f"  ERROR: {msg}")

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)
        print(f"  WARN:  {msg}")

    def ok(self, msg: str) -> None:
        print(f"  ok:    {msg}")


def scan_text_for_secrets(text: str) -> list[tuple[str, int]]:
    hits = []
    for name, pat in SECRET_PATTERNS:
        n = len(pat.findall(text))
        if n:
            hits.append((name, n))
    return hits


def scan_file_for_secrets(path: Path) -> list[tuple[str, int]]:
    try:
        text = path.read_bytes().decode("utf-8", errors="replace")
    except OSError:
        return []
    return scan_text_for_secrets(text)


def human(n: int) -> str:
    for unit in ("B", "KB", "MB", "GB"):
        if n < 1024 or unit == "GB":
            return f"{n:.1f} {unit}" if unit != "B" else f"{n} B"
        n /= 1024
    return str(n)


def move_aside(path: Path) -> None:
    if path.exists():
        stamp = time.strftime("%Y%m%dT%H%M%S", time.localtime(path.stat().st_mtime))
        dest = path.with_name(f"{path.stem}.{stamp}{path.suffix}")
        i = 1
        while dest.exists():
            dest = path.with_name(f"{path.stem}.{stamp}-{i}{path.suffix}")
            i += 1
        path.rename(dest)
        print(f"  moved existing {path.name} aside -> {dest.name}")


def request_case_ids() -> list[str]:
    with REQUESTS_CSV.open(encoding="utf-8", newline="") as f:
        return [row["case_id"] for row in csv.DictReader(f)]


# --------------------------------------------------------------------------
# output.csv validation (read-only)
# --------------------------------------------------------------------------
def check_output_csv(rep: Report) -> int | None:
    """Validate output.csv. Returns number of data rows, or None if absent."""
    print(f"\n[output.csv] {OUTPUT_CSV}")
    if not OUTPUT_CSV.exists():
        rep.error("output.csv not found at the repository root - generate it by running the solution (python code/main.py).")
        return None
    raw = OUTPUT_CSV.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        rep.error("file starts with a UTF-8 BOM; header would not match exactly.")
        raw = raw[3:]
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as e:
        rep.error(f"not valid UTF-8: {e}")
        return None
    rep.ok("UTF-8 decodes")
    crlf = text.count("\r\n")
    lone_cr = text.count("\r") - crlf
    if crlf or lone_cr:
        rep.error(f"line endings are not LF-only ({crlf} CRLF, {lone_cr} bare CR).")
    else:
        rep.ok("LF line endings")
    if not text.endswith("\n"):
        rep.warn("file does not end with a newline.")

    reader = csv.reader(io.StringIO(text, newline=""))
    try:
        rows = list(reader)
    except csv.Error as e:
        rep.error(f"CSV parse error: {e}")
        return None
    if not rows:
        rep.error("file is empty.")
        return 0
    header, data = rows[0], rows[1:]
    if header != EXPECTED_HEADER:
        rep.error(f"header mismatch.\n           expected: {','.join(EXPECTED_HEADER)}\n           got:      {','.join(header)}")
    else:
        rep.ok("header matches exactly")

    expected_ids = request_case_ids()
    expected_set = set(expected_ids)
    seen: dict[str, int] = {}
    problems: list[str] = []
    for i, row in enumerate(data, start=2):
        if len(row) != len(EXPECTED_HEADER):
            problems.append(f"record {i}: {len(row)} fields (expected {len(EXPECTED_HEADER)})")
            continue
        rec = dict(zip(EXPECTED_HEADER, row))
        cid = rec["case_id"]
        seen[cid] = seen.get(cid, 0) + 1
        for col in JSON_COLS:
            cell = rec[col]
            if "\n" in cell or "\r" in cell:
                problems.append(f"{cid}: {col} is not single-line")
            try:
                val = json.loads(cell)
            except (json.JSONDecodeError, TypeError) as e:
                problems.append(f"{cid}: {col} is not valid JSON ({e.msg if hasattr(e, 'msg') else e})")
                continue
            if not isinstance(val, list):
                problems.append(f"{cid}: {col} is not a JSON array")
            elif not all(isinstance(x, dict) for x in val):
                problems.append(f"{cid}: {col} contains non-object elements")
        ub = rec["unallocated_budget_usd"].strip()
        try:
            float(ub)
        except ValueError:
            problems.append(f"{cid}: unallocated_budget_usd is not numeric ({ub!r})")
        if not rec["rationale"].strip():
            problems.append(f"{cid}: rationale is empty")

    dups = sorted(c for c, n in seen.items() if n > 1)
    missing = [c for c in expected_ids if c not in seen]
    extra = sorted(c for c in seen if c not in expected_set)
    print(f"  info:  {len(data)} data records; {len(expected_ids)} scored requests")
    if len(data) != len(expected_ids):
        rep.error(f"record count {len(data)} != scored request count {len(expected_ids)}")
    if dups:
        rep.error(f"{len(dups)} duplicate case_id(s): {', '.join(dups[:10])}{' ...' if len(dups) > 10 else ''}")
    if missing:
        rep.error(f"{len(missing)} missing case_id(s): {', '.join(missing[:10])}{' ...' if len(missing) > 10 else ''}")
    if extra:
        rep.error(f"{len(extra)} unexpected case_id(s): {', '.join(extra[:10])}{' ...' if len(extra) > 10 else ''}")
    if not (dups or missing or extra) and len(data) == len(expected_ids):
        rep.ok("case_id coverage matches dataset/marketing_requests.csv")
    if problems:
        for p in problems[:25]:
            rep.error(p)
        if len(problems) > 25:
            rep.error(f"... and {len(problems) - 25} more cell problems")
    else:
        rep.ok("all *_json cells are single-line JSON arrays of objects")
    print("  note:  output.csv was only read; fix the solution and rerun it if anything above failed.")
    return len(data)


# --------------------------------------------------------------------------
# code.zip
# --------------------------------------------------------------------------
def collect_code_files() -> list[Path]:
    """Return sorted list of files (relative to code/) to include."""
    files: set[Path] = set()

    def excluded(rel: Path) -> bool:
        parts = rel.parts
        if any(p in EXCLUDED_DIR_NAMES for p in parts[:-1]):
            return True
        name = rel.name
        if name == ".env" or (name.startswith(".env.") and name != ".env.example"):
            return True
        if name.endswith((".pyc", ".pyo", ".zip")):
            return True
        if parts[0] == "cache":  # cache/llm/*.json, cache/media/*.json, the usage ledger and run metadata
            if len(parts) == 2 and (name == "usage.jsonl" or (name.startswith("run-") and name.endswith(".json"))):
                return False
            return not (len(parts) == 3 and parts[1] in ("llm", "media") and name.endswith(".json"))
        return False

    for p in CODE.rglob("*"):
        if not p.is_file():
            continue
        rel = p.relative_to(CODE)
        if excluded(rel):
            continue
        name = rel.name
        top = rel.parts[0]
        include = False
        if name.endswith(".py"):
            include = True
        elif len(rel.parts) == 1 and name in ("README.md", "requirements.txt", ".env.example"):
            include = True
        elif top == "evaluation" and len(rel.parts) == 2 and name.endswith((".md", ".py")):
            include = True
        elif top == "traces" and len(rel.parts) == 2 and name.endswith(".json"):
            include = True
        elif top == "cache":
            include = True  # already filtered by excluded()
        elif top == "agent" and name.endswith((".md", ".txt", ".json", ".yaml", ".yml", ".j2", ".prompt")):
            include = True  # prompts/config shipped with the agent package
        if include:
            files.add(rel)
    return sorted(files, key=lambda r: r.as_posix())


def check_code_prereqs(rep: Report, output_rows: int | None) -> None:
    print("\n[code.zip prerequisites]")
    for rel in ("evaluation/evaluation.md", "evaluation/usage_report.md"):
        p = CODE / rel
        if not p.exists():
            rep.error(f"code/{rel} is missing")
        elif not p.read_text(encoding="utf-8", errors="replace").strip():
            rep.error(f"code/{rel} is empty")
        else:
            rep.ok(f"code/{rel} present ({human(p.stat().st_size)})")
    for rel in ("README.md", "requirements.txt", "main.py"):
        if not (CODE / rel).exists():
            rep.error(f"code/{rel} is missing")
    traces = sorted((CODE / "traces").glob("*.json")) if (CODE / "traces").is_dir() else []
    if output_rows is None:
        target = len(request_case_ids())
        rep.warn(f"output.csv absent; comparing trace count to {target} scored requests instead")
    else:
        target = output_rows
    if len(traces) < target:
        rep.error(f"code/traces has {len(traces)} .json files, fewer than {target} expected rows")
    else:
        rep.ok(f"code/traces has {len(traces)} .json files (>= {target})")
    names = {t.stem for t in traces}
    missing = [c for c in request_case_ids() if c not in names]
    if missing:
        rep.warn(f"{len(missing)} scored case(s) have no traces/<case_id>.json: {', '.join(missing[:8])}{' ...' if len(missing) > 8 else ''}")


def cmd_check(_args) -> int:
    rep = Report()
    rows = check_output_csv(rep)
    check_code_prereqs(rep, rows)
    print(f"\nSummary: {len(rep.errors)} error(s), {len(rep.warnings)} warning(s)")
    return 1 if rep.errors else 0


def cmd_code(args) -> int:
    rep = Report()
    rows = None
    if OUTPUT_CSV.exists():
        rows = check_output_csv(rep)
        rep.errors.clear()  # CSV problems are reported by `check`; they do not block packaging
    check_code_prereqs(rep, rows)

    files = collect_code_files()
    print(f"\n[code.zip contents] {len(files)} files")
    groups: dict[str, list[int]] = {}
    total = 0
    secret_hits = []
    for rel in files:
        size = (CODE / rel).stat().st_size
        total += size
        key = rel.parts[0] + "/" if len(rel.parts) > 1 else "(root)"
        if rel.parts[0] == "cache":
            key = "/".join(rel.parts[:2]) + "/"
        g = groups.setdefault(key, [0, 0])
        g[0] += 1
        g[1] += size
        hits = scan_file_for_secrets(CODE / rel)
        if hits:
            secret_hits.append((rel, hits))
    for key in sorted(groups):
        print(f"  {key:<22} {groups[key][0]:>5} files  {human(groups[key][1]):>10}")
    if args.verbose or args.dry_run:
        for rel in files:
            if rel.parts[0] not in ("traces", "cache"):
                print(f"    {rel.as_posix()}")
    print(f"  total uncompressed: {human(total)}")
    if secret_hits:
        for rel, hits in secret_hits:
            rep.error(f"secret pattern in code/{rel.as_posix()}: {', '.join(f'{c}x {n}' for n, c in hits)}")
    else:
        rep.ok("no secret patterns found in included files")

    if args.dry_run:
        print(f"\n[dry run] nothing written. {len(rep.errors)} blocking error(s).")
        return 1 if rep.errors else 0
    if rep.errors:
        print("\nRefusing to build code.zip until the errors above are fixed.")
        return 1

    if STAGE.exists():
        shutil.rmtree(STAGE)
    STAGE.mkdir()
    for rel in files:
        dst = STAGE / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(CODE / rel, dst)
    zpath = ROOT / "code.zip"
    move_aside(zpath)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as zf:
        for rel in files:
            zf.write(STAGE / rel, rel.as_posix())
    with zipfile.ZipFile(zpath) as zf:
        bad = zf.testzip()
        names = zf.namelist()
    if bad:
        print(f"  ERROR: integrity check failed at {bad}")
        return 1
    for must in ("README.md", "main.py", "requirements.txt", "evaluation/evaluation.md", "evaluation/usage_report.md"):
        if must not in names:
            print(f"  ERROR: {must} missing from code.zip root")
            return 1
    print(f"\nBuilt {zpath} ({human(zpath.stat().st_size)}, {len(names)} entries); staged copy in {STAGE.name}/")
    return 0


# --------------------------------------------------------------------------
# chat_transcript.zip
# --------------------------------------------------------------------------
def find_claude_project_dir() -> Path | None:
    encoded = re.sub(r"[^A-Za-z0-9]", "-", str(ROOT))
    for cand in (CLAUDE_PROJECTS / encoded, CLAUDE_PROJECTS / encoded.lower()):
        if cand.is_dir():
            return cand
    if CLAUDE_PROJECTS.is_dir():
        for d in CLAUDE_PROJECTS.iterdir():
            if d.is_dir() and d.name.lower() == encoded.lower():
                return d
    return None


def cmd_transcript(args) -> int:
    rep = Report()
    print("\n[log.txt]")
    if not LOG_TXT.exists() or not LOG_TXT.read_text(encoding="utf-8", errors="replace").strip():
        rep.error("log.txt missing or empty beside AGENTS.md")
    else:
        log = LOG_TXT.read_text(encoding="utf-8", errors="replace")
        if "SESSION START" not in log:
            rep.warn("log.txt has no SESSION START entry")
        for label in ("User Prompt:", "Agent Response Summary:", "Actions:", "Context:"):
            if label not in log:
                rep.warn(f"log.txt lacks section label {label!r}")
        if b"\r\n" in LOG_TXT.read_bytes():
            rep.warn("log.txt contains CRLF line endings (AGENTS.md asks for LF)")
        hits = scan_text_for_secrets(log)
        if hits:
            rep.error(f"secret pattern in log.txt: {hits} - redact it by hand before packaging")
        else:
            rep.ok(f"log.txt present ({human(LOG_TXT.stat().st_size)}), no secret patterns")

    print("\n[Claude Code sessions]")
    proj = find_claude_project_dir()
    if proj is None:
        rep.error(f"no Claude Code project folder for {ROOT} under {CLAUDE_PROJECTS}")
        return 1
    print(f"  project folder: {proj}")
    sessions = sorted(proj.glob("*.jsonl"), key=lambda p: p.stat().st_mtime)
    if args.session:
        wanted = set(args.session)
        sessions = [s for s in sessions if s.stem in wanted]
        for w in wanted - {s.stem for s in sessions}:
            rep.error(f"session {w} not found")
    if not sessions:
        rep.error("no session .jsonl files selected")
        return 1

    # (source, relative path under agent-trace/claude-code/)
    to_stage: list[tuple[Path, Path]] = []
    now = time.time()
    for s in sessions:
        mt = s.stat().st_mtime
        print(f"  session {s.stem}  {time.strftime('%Y-%m-%d %H:%M', time.localtime(mt))}  {human(s.stat().st_size)}")
        if now - mt < 120:
            rep.warn(f"session {s.stem} was modified <2 min ago; it may still be open - close it first so the trace is complete")
        to_stage.append((s, Path(s.name)))
        side = proj / s.stem  # subagents/ and tool-results/ of this session
        if side.is_dir():
            for f in sorted(side.rglob("*")):
                if f.is_file():
                    to_stage.append((f, Path(s.stem) / f.relative_to(side)))
            n_sub = len(list(side.glob("subagents/*.jsonl")))
            print(f"    + {sum(1 for f in side.rglob('*') if f.is_file())} associated file(s) ({n_sub} subagent trace(s))")
    print("  (memory/ and settings files are not included)")

    print("\n[secret scan of session files]")
    flagged: dict[Path, list[tuple[str, int]]] = {}
    for src, rel in to_stage:
        hits = scan_file_for_secrets(src)
        if hits:
            flagged[rel] = hits
            print(f"  FLAG: {rel.as_posix()}: {', '.join(f'{c}x {n}' for n, c in hits)}")
    if not flagged:
        rep.ok("no secret patterns found")
    elif not args.redact:
        rep.error("secret patterns found; rerun with --redact to mask them in the staged copies "
                  "(and record the redaction in log.txt), or exclude the session")
    print("  reminder: also inspect staged copies by hand for tokens, cookies, passwords and personal data.")

    if args.dry_run:
        print(f"\n[dry run] nothing written. {len(rep.errors)} blocking error(s).")
        return 1 if rep.errors else 0
    if rep.errors:
        print("\nRefusing to build chat_transcript.zip until the errors above are fixed.")
        return 1

    if TRACE_STAGE.exists():
        shutil.rmtree(TRACE_STAGE)
    dest_root = TRACE_STAGE / "claude-code"
    redacted = 0
    for src, rel in to_stage:
        dst = dest_root / rel
        dst.parent.mkdir(parents=True, exist_ok=True)
        if rel in flagged:
            text = src.read_bytes().decode("utf-8", errors="surrogateescape")
            for _, pat in SECRET_PATTERNS:
                text, n = pat.subn("[REDACTED]", text)
                redacted += n
            dst.write_bytes(text.encode("utf-8", errors="surrogateescape"))
        else:
            shutil.copy2(src, dst)
    if redacted:
        print(f"  redacted {redacted} match(es) in staged copies - describe this redaction in log.txt")
    for f in dest_root.rglob("*"):
        if f.is_file() and scan_file_for_secrets(f):
            print(f"  ERROR: staged {f} still matches a secret pattern")
            return 1

    at_zip = ROOT / "agent-trace.zip"
    ct_zip = ROOT / "chat_transcript.zip"
    move_aside(at_zip)
    move_aside(ct_zip)
    with zipfile.ZipFile(at_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in sorted(TRACE_STAGE.rglob("*")):
            if f.is_file():
                zf.write(f, f.relative_to(ROOT).as_posix())
    with zipfile.ZipFile(at_zip) as zf:
        if zf.testzip():
            print("  ERROR: agent-trace.zip failed integrity check")
            return 1
        n_at = len(zf.namelist())
    with zipfile.ZipFile(ct_zip, "w", zipfile.ZIP_DEFLATED) as zf:
        zf.write(LOG_TXT, "log.txt")
        zf.write(at_zip, "agent-trace.zip")
    with zipfile.ZipFile(ct_zip) as zf:
        names = sorted(zf.namelist())
        ok = zf.testzip() is None
    if names != ["agent-trace.zip", "log.txt"] or not ok:
        print(f"  ERROR: chat_transcript.zip root is {names} (integrity ok={ok})")
        return 1
    print(f"\nBuilt {at_zip.name} ({n_at} entries under agent-trace/claude-code/, {human(at_zip.stat().st_size)})")
    print(f"Built {ct_zip.name} ({human(ct_zip.stat().st_size)}): {names}")
    return 0


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check", help="validate output.csv and code.zip prerequisites (read-only)")
    pc = sub.add_parser("code", help="stage code/ and build code.zip")
    pc.add_argument("--dry-run", action="store_true", help="list contents and size only")
    pc.add_argument("--verbose", action="store_true", help="list every non-trace file")
    pt = sub.add_parser("transcript", help="build agent-trace.zip and chat_transcript.zip (run last)")
    pt.add_argument("--session", action="append", help="Claude Code session id to include (repeatable; default all)")
    pt.add_argument("--redact", action="store_true", help="mask secret matches in staged copies instead of refusing")
    pt.add_argument("--dry-run", action="store_true", help="list and scan only")
    args = ap.parse_args(argv)
    if not (CODE.is_dir() and REQUESTS_CSV.exists()):
        print("Run this from the repository root (code/ and dataset/marketing_requests.csv must exist).")
        return 2
    return {"check": cmd_check, "code": cmd_code, "transcript": cmd_transcript}[args.cmd](args)


if __name__ == "__main__":
    sys.exit(main())
