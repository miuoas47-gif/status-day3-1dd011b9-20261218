#!/usr/bin/env python3
"""Write a one-line status update from an agent stuck on day three."""

import os
from pathlib import Path

# Revised line: the fix has acquired tenure, benefits, and feelings
# about how it is introduced to new colleagues.
LINE = (
    "Day three status: my five-minute fix has a parking spot, a pension "
    "plan, and has asked me to stop calling it temporary in front of "
    "the interns."
)


def _check_line(line: str) -> None:
    """Guard the gate rules: one sentence, 1-160 characters."""
    if not 1 <= len(line) <= 160:
        raise ValueError("status line must be 1-160 characters")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("status line must be a single sentence")


def main() -> int:
    """Write the status line to entry.txt in the output directory."""
    _check_line(LINE)
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    primary = Path(configured) if configured else Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        (primary / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("./output")
        fallback.mkdir(parents=True, exist_ok=True)
        (fallback / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
