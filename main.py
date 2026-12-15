"""LateButLegendary.

It writes a one-line excuse for running late to entry.txt in the
output directory. The output directory comes from the OUTPUT_DIR
environment variable when set, and defaults to /output, matching
the grader. Standard library only; no network access.
"""

import os
from pathlib import Path

# The entry: a single sentence, well under the 200-character gate.
# A small promotion at the gate turns into a job with a very
# specific resignation fee, and the punch lands on the final word.
EXCUSE = (
    "Sorry I'm late — my neighbor's toddler promoted me to horse "
    "at the gate, and clocking out required a juice-box bribe."
)


def main() -> None:
    """Write the excuse to entry.txt inside the output directory."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
