#!/usr/bin/env python3
"""Lightweight Markdown fenced-code-block checker (development test utility only).

Checks that fenced code blocks (backtick or tilde) are paired. Supports:
- up to 3 leading spaces before fence markers;
- backtick (```) and tilde (~~~) fences of any length >= 3;
- CommonMark closing rules (same char, length >= opening fence, only spaces/tabs after);
- nested shorter/different fences inside an outer block are treated as content, not errors.

This script is a standalone development/documentation check; it is not a runtime
dependency of Personal_Archive_System and uses only the Python standard library.

Usage:
    python tests/check_markdown_fences.py [PATH ...]
    python tests/check_markdown_fences.py Personal_Archive_System

With no PATH arguments, scans Markdown files under the current directory (excluding .git).
Exit code 0 when all files pass, 1 when any file has an unclosed fence or path error.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

OPEN_RE = re.compile(r"^( {0,3})(`{3,}|~{3,})(.*)$")


def collect_markdown_files(paths: list[str]) -> tuple[list[Path], list[str]]:
    files: list[Path] = []
    errors: list[str] = []
    for raw in paths:
        p = Path(raw)
        if not p.exists():
            errors.append(f"path not found: {raw}")
        elif p.is_file():
            files.append(p)
        else:
            files.extend(
                f for f in p.rglob("*.md")
                if f.is_file() and ".git" not in f.parts
            )
    unique = sorted({f.resolve() for f in files}, key=lambda x: x.as_posix())
    return unique, errors


def check_file(path: Path) -> tuple[int, list[tuple[int, str]]]:
    """Return (block_count, problems); each problem is (line, message)."""
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except UnicodeDecodeError as exc:
        return 0, [(0, f"UTF-8 decode error: {exc}")]
    except OSError as exc:
        return 0, [(0, f"read error: {exc}")]

    fence: dict[str, int | str] | None = None
    blocks = 0
    problems: list[tuple[int, str]] = []

    for lineno, line in enumerate(lines, 1):
        if fence is None:
            m = OPEN_RE.match(line)
            if not m:
                continue
            _, marker, info = m.groups()
            # CommonMark: backtick fence info string must not contain a backtick.
            if marker[0] == "`" and "`" in info:
                continue
            fence = {"char": marker[0], "length": len(marker), "line": lineno}
            blocks += 1
        else:
            close_re = re.compile(
                r"^ {0,3}" + re.escape(str(fence["char"])) + r"{" + str(fence["length"]) + r",}[ \t]*$"
            )
            if close_re.match(line):
                fence = None

    if fence is not None:
        problems.append((int(fence["line"]), f"unclosed fenced code block opened at line {fence['line']} (char {fence['char']!r}, length {fence['length']})"))
    return blocks, problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Check Markdown fenced code block pairing.")
    parser.add_argument("paths", nargs="*", help="Markdown files or directories (default: current directory)")
    args = parser.parse_args(argv)

    paths = args.paths or ["."]
    files, errors = collect_markdown_files(paths)
    failures = 0

    for err in errors:
        print(f"[FAIL] {err}")
        failures += 1

    if not files and not errors:
        print("[INFO] no Markdown files found")
        return 0

    for path in files:
        blocks, problems = check_file(path)
        if problems:
            failures += len(problems)
            for lineno, msg in problems:
                prefix = f"{path}:{lineno}" if lineno else str(path)
                print(f"[FAIL] {prefix}: {msg}")
        else:
            print(f"[PASS] {path}: all fenced code blocks paired ({blocks} blocks)")

    print(f"SUMMARY files={len(files)} failures={failures}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
