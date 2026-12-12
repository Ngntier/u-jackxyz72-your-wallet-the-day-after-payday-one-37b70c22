#!/usr/bin/env python3
"""One honest line from a wallet, the morning after payday."""

import os
from pathlib import Path

LINE = (
    "Yesterday I held a whole salary; today it's a gym membership you'll "
    "use twice, three free trials ending Tuesday, and one receipt folded "
    "small enough to pretend it never happened."
)


def confession() -> str:
    # The wallet keeps the evidence even when its owner will not.
    return LINE


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(confession() + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
