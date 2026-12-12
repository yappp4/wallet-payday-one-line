#!/usr/bin/env python3
"""Your Wallet the Day After Payday: One Honest Line.

Writes the wallet's one honest line to entry.txt in the output
directory named by MAKEFUN_OUTPUT_DIR (fallback /output).
Stdlib only; no network.
"""
import os

LINE = (
    "Friday I held $386 like a landlord; Saturday the actual landlord "
    "took $382 in rent, and Monday I'm holding $4, rehearsing how to "
    "beg the $4.50 bus driver."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
