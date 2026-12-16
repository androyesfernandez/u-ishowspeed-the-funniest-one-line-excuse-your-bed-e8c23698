"""Bed excuse entry: the pillow snitched, so the bed is enforcing it.

The joke in one breath: you mumbled a promise in your sleep, your own
pillow reported it, and the bed treats that mumble as a contract.
Writes the single line to entry.txt under OUTPUT_DIR (default /output).
"""

from pathlib import Path
import os

EXCUSE = "Your pillow snitched to me: you mumbled 'five more minutes' asleep. Legally binding."


def emit() -> Path:
    # Gate guard: exactly one line, 1-280 chars, never blank.
    if not 1 <= len(EXCUSE) <= 280 or not EXCUSE.strip():
        raise ValueError("excuse outside the 1-280 character gate")
    if "\n" in EXCUSE or "\r" in EXCUSE:
        raise ValueError("excuse must stay on a single line")
    folder = Path(os.environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
