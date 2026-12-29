#!/usr/bin/env python3
"""Validate all Markdown and JSON files in the game-design-research repository.

Checks:
1. LF line endings only (no CRLF).
2. All relative Markdown links and image paths resolve to existing files on disk.
3. All Mermaid code blocks use supported headers and contain no raw HTML tags.
4. No stray unescaped currency '$' outside code blocks, inline code, $$...$$, and inline LaTeX math.
5. No leaked local machine paths (home directories or IDE cache folders).
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
MD_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
MERMAID_RE = re.compile(r"```mermaid\s*\n(.*?)```", re.DOTALL)
INLINE_MATH_RE = re.compile(r"(?<!\\)\$(?!\s)([^$\n]*[\\_^=][^$\n]*?)(?<!\s)(?<!\\)\$")
VALID_MERMAID_HEADERS = (
    "flowchart ",
    "graph ",
    "sequenceDiagram",
    "stateDiagram-v2",
    "xychart-beta",
)
HTML_TAG_RE = re.compile(r"<br\s*/?>|<b>|</b>|<i>|</i>|<div>|</div>|<span>|</span>", re.IGNORECASE)
LEAK_PATTERNS = (
    re.compile(r"/home/" + r"antigravity"),
    re.compile(r"\.gemini/" + r"jetski"),
    re.compile(r"/Users/"),
)


def iter_files(suffixes: tuple[str, ...]) -> list[Path]:
    files: list[Path] = []
    for p in sorted(REPO_ROOT.rglob("*")):
        if ".git" in p.parts or "__pycache__" in p.parts or "_site" in p.parts or "_books" in p.parts or "node_modules" in p.parts:
            continue
        if p.is_file() and p.suffix.lower() in suffixes:
            files.append(p)
    return files


def check_workflows() -> tuple[int, list[str]]:
    wf_dir = REPO_ROOT / ".github" / "workflows"
    if not wf_dir.exists():
        return 0, []
    wf_files = sorted(p for p in wf_dir.iterdir() if p.is_file() and p.suffix in (".yml", ".yaml"))
    errs: list[str] = []
    sha_pin_re = re.compile(r"uses:\s+[^\s@]+@[0-9a-f]{40}\s+#\s*v\S+")
    for wf in wf_files:
        rel = wf.relative_to(REPO_ROOT)
        raw = wf.read_bytes()
        if b"\r\n" in raw:
            errs.append(f"{rel}: contains CRLF line endings")
        text = raw.decode("utf-8", errors="replace")
        if not re.search(r"^permissions:\s*\n\s+contents:\s*read\b", text, re.MULTILINE):
            errs.append(f"{rel}: missing top-level 'permissions: contents: read'")
        if not re.search(r"^concurrency:", text, re.MULTILINE):
            errs.append(f"{rel}: missing top-level 'concurrency:' block")
        # Check every job under jobs: has timeout-minutes
        if "jobs:" in text:
            jobs_part = text.split("jobs:", 1)[1]
            job_blocks = re.split(r"(?m)^  ([a-zA-Z0-9_-]+):\s*$", jobs_part)
            for idx in range(1, len(job_blocks), 2):
                jname, jbody = job_blocks[idx], job_blocks[idx + 1]
                if "timeout-minutes:" not in jbody and not re.search(r"(?m)^    uses:\s*\./", jbody):
                    errs.append(f"{rel}: job '{jname}' missing timeout-minutes:")
        for ln_no, line in enumerate(text.splitlines(), 1):
            st = line.strip()
            if (st.startswith("uses:") or st.startswith("- uses:")) and not re.search(r"uses:\s*\./", st):
                if not sha_pin_re.search(line):
                    errs.append(f"{rel}:{ln_no}: action not pinned to 40-char SHA with # vX.Y.Z comment -> {st}")
        # Check run: blocks for untrusted github.event.* interpolation
        in_run_block = False
        run_indent = 0
        for ln_no, line in enumerate(text.splitlines(), 1):
            if re.match(r"^\s*run:\s*", line):
                in_run_block = True
                run_indent = len(line) - len(line.lstrip())
                if "${{ github.event." in line:
                    errs.append(f"{rel}:{ln_no}: untrusted github.event.* interpolation in run:")
                continue
            if in_run_block:
                if not line.strip():
                    continue
                cur_indent = len(line) - len(line.lstrip())
                if cur_indent <= run_indent:
                    in_run_block = False
                elif "${{ github.event." in line:
                    errs.append(f"{rel}:{ln_no}: untrusted github.event.* interpolation in run: block")
    return len(wf_files), errs


def check_markdown(path: Path) -> list[str]:
    errs: list[str] = []
    rel = path.relative_to(REPO_ROOT)
    raw_bytes = path.read_bytes()
    if b"\r\n" in raw_bytes:
        errs.append(f"{rel}: contains CRLF line endings")

    text = raw_bytes.decode("utf-8", errors="replace")

    for pat in LEAK_PATTERNS:
        if pat.search(text):
            errs.append(f"{rel}: contains leaked local path matching {pat.pattern!r}")

    # Strip fenced code blocks before link and dollar checks
    lines = text.splitlines()
    in_fence = False
    in_display_math = False
    non_code_lines: list[tuple[int, str]] = []
    for ln_no, line in enumerate(lines, 1):
        st = line.lstrip()
        if st.startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if st.startswith("$$"):
            if st.rstrip().count("$$") == 1:
                in_display_math = not in_display_math
            continue
        if in_display_math:
            continue
        non_code_lines.append((ln_no, line))

    # Relative link / image checks (skip inline backtick spans)
    for ln_no, line in non_code_lines:
        parts = re.split(r"(`[^`]*`)", line)
        for idx, part in enumerate(parts):
            if idx % 2 == 1:
                continue
            for m in MD_LINK_RE.finditer(part):
                target = m.group(1).strip()
                if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                    continue
                path_part = target.split("#", 1)[0].split("?", 1)[0]
                if not path_part:
                    continue
                resolved = (path.parent / path_part).resolve()
                if not resolved.exists():
                    errs.append(f"{rel}:{ln_no}: broken relative link -> {target}")
            # Currency $ check
            no_math = INLINE_MATH_RE.sub("", part)
            for dm in re.finditer(r"(?<!\\)\$", no_math):
                ctx = no_math[max(0, dm.start() - 8) : dm.end() + 16]
                errs.append(f"{rel}:{ln_no}: stray unescaped '$' -> {ctx!r}")

    # Mermaid checks
    for idx, blk in enumerate(MERMAID_RE.findall(text), 1):
        blk_lines = [ln.strip() for ln in blk.splitlines() if ln.strip() and not ln.strip().startswith("%%")]
        if not blk_lines or not any(blk_lines[0].startswith(h) for h in VALID_MERMAID_HEADERS):
            errs.append(f"{rel}: mermaid #{idx} invalid header: {blk_lines[0] if blk_lines else 'EMPTY'}")
        if HTML_TAG_RE.search(blk):
            errs.append(f"{rel}: mermaid #{idx} contains raw HTML tag")

    return errs


def check_json(path: Path) -> list[str]:
    errs: list[str] = []
    rel = path.relative_to(REPO_ROOT)
    raw = path.read_bytes()
    if b"\r\n" in raw:
        errs.append(f"{rel}: contains CRLF line endings")
    text = raw.decode("utf-8", errors="replace")
    for pat in LEAK_PATTERNS:
        if pat.search(text):
            errs.append(f"{rel}: contains leaked local path matching {pat.pattern!r}")
    try:
        json.loads(text)
    except json.JSONDecodeError as exc:
        errs.append(f"{rel}: invalid JSON ({exc})")
    return errs


def check_line_endings() -> tuple[int, list[str]]:
    exts = {".md", ".json", ".py", ".yml", ".yaml"}
    skip = {".git", "__pycache__", "_site", "_books", "node_modules"}
    count = 0
    errs: list[str] = []
    for p in sorted(REPO_ROOT.rglob("*")):
        if not p.is_file() or p.suffix.lower() not in exts:
            continue
        if skip.intersection(p.relative_to(REPO_ROOT).parts):
            continue
        count += 1
        if b"\r\n" in p.read_bytes():
            errs.append(f"{p.relative_to(REPO_ROOT)}: contains CRLF line endings")
    return count, errs


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--format-check",
        action="store_true",
        help="Check LF line endings across Markdown, JSON, Python, and YAML files.",
    )
    args = parser.parse_args()

    if args.format_check:
        file_count, errors = check_line_endings()
        print(f"Checked LF line endings across {file_count} files.")
        if errors:
            print(f"FAILED with {len(errors)} error(s):")
            for e in errors[:50]:
                print(f"  - {e}")
            return 1
        print("PASS: all checked files use LF line endings.")
        return 0

    md_files = iter_files((".md",))
    json_files = iter_files((".json",))
    py_files = iter_files((".py",))
    errors: list[str] = []

    for f in md_files:
        errors.extend(check_markdown(f))
    for f in json_files:
        errors.extend(check_json(f))
    for f in py_files:
        raw = f.read_bytes()
        rel = f.relative_to(REPO_ROOT)
        if b"\r\n" in raw:
            errors.append(f"{rel}: contains CRLF line endings")
        if f.name == "validate_repo.py":
            continue
        text = raw.decode("utf-8", errors="replace")
        for pat in LEAK_PATTERNS:
            if pat.search(text):
                errors.append(f"{rel}: contains leaked local path matching {pat.pattern!r}")

    wf_count, wf_errs = check_workflows()
    errors.extend(wf_errs)

    print(
        f"Validated {len(md_files)} Markdown, {len(json_files)} JSON, {len(py_files)} Python, and {wf_count} workflow files."
    )
    if errors:
        print(f"FAILED with {len(errors)} error(s):")
        for e in errors[:50]:
            print(f"  - {e}")
        return 1
    print("PASS: zero validation errors.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
