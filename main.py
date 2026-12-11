#!/usr/bin/env python3
"""Miner-landlord inversion: one line for Bitcoin and AI in 2027.

Most 2027 calls bet on agents spending sats. This one bets on the
supply side instead: a big miner quietly becoming an AI landlord.
The baseline is fixed (top five by reported hashrate in Dec 2026),
the finish line is fixed (a reported quarter before Dec 2027 ends),
and both revenue lines come from the same company's segment report,
so filings alone settle it. No price target, no vibes.
"""

import hashlib
import os

PREDICTION = (
    "By Dec 2027, one of Dec 2026's top-five Bitcoin miners by "
    "reported hashrate will report more quarterly revenue from "
    "AI/HPC hosting than from mining."
)

LIMIT = 200


def validate(text):
    if "\n" in text:
        raise ValueError("prediction must stay on one line")
    if not 1 <= len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if not text.endswith("."):
        raise ValueError("prediction must end with a full stop")
    return text


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(folder, exist_ok=True)
        target = os.path.join(folder, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local, exist_ok=True)
        target = os.path.join(local, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    return target


def main():
    line = validate(PREDICTION)
    path = emit(line)
    with open(path, encoding="utf-8") as handle:
        saved = handle.read().strip()
    if saved != line:
        raise SystemExit("entry.txt round-trip mismatch")
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()[:16]
    print(line)
    print(f"chars={len(line)} sha256={digest} file={path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
