#!/usr/bin/env python3
"""Tulis teks entri one-liner ke lokasi output yang tersedia."""

from pathlib import Path

ENTRY = (
    "Day 3: my before-lunch quick fix shipped! I added one null check, "
    "found the bug holding checkout together, rebuilt checkout, and am "
    "now in the runbook as its emergency contact."
)


def target_path() -> Path:
    # Utamakan /output; kalau direktori itu tidak bisa dibuat/ditulis,
    # main() akan jatuh ke ./entry.txt di direktori kerja saat ini.
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        return preferred
    except OSError:
        return Path.cwd() / "entry.txt"


def main() -> None:
    destination = target_path()
    try:
        destination.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path.cwd() / "entry.txt"
        fallback.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
