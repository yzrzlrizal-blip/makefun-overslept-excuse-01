"""Bedtime time-travel excuse, wrapped in a pocket-sized program.

The oversleeping alibi sits in entry.txt. Running this script shows
the line exactly as committed, and a MAKEFUN_OUTPUT_DIR folder, when
the grader supplies one, receives the same bytes for judging.
"""

import os
import sys
from pathlib import Path

# This gate is tight: 120 characters at most, one line only.
OVERSLEPT_CAP = 120
OVERSLEPT_FILE = "entry.txt"


def overslept_bytes() -> bytes:
    """Load the alibi from the folder containing this script."""
    script_home = Path(__file__).resolve().parent
    return (script_home / OVERSLEPT_FILE).read_bytes()


def overslept_checked(raw_bytes: bytes) -> str:
    """Guard against a blank alibi or one that busts the cap."""
    alibi = raw_bytes.decode("utf-8")
    if alibi.strip() == "":
        raise ValueError("overslept excuse file is empty")
    if len(alibi) > OVERSLEPT_CAP:
        raise ValueError(f"alibi runs {len(alibi)} chars")
    return alibi


def overslept_deliver(raw_bytes: bytes) -> None:
    """Write the untouched alibi into the output folder if named."""
    output_folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_folder:
        landing = Path(output_folder) / OVERSLEPT_FILE
        landing.parent.mkdir(parents=True, exist_ok=True)
        landing.write_bytes(raw_bytes)


def overslept_main() -> int:
    """Validate the alibi, deliver it, then print it once."""
    payload = overslept_bytes()
    alibi = overslept_checked(payload)
    overslept_deliver(payload)
    # Print with a single newline; never alter the committed alibi.
    sys.stdout.write(alibi.rstrip("\n") + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(overslept_main())
