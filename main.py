"""The Funniest One-Line Excuse Your Alarm Clock Gave for Not Waking You.

Writes one funny line, at most 200 characters, to entry.txt in the
output directory: the alarm clock's own excuse for not waking its owner.

Craft, from this bounty's judge brief (funny on first read, a sharp
twist, and concrete alarm-clock detail -- snooze buttons, 7 A.M. dread,
being thrown across the room -- in the clock's own voice) and the
pattern of strong one-line entries in similar bounties (first-person
object, a concrete count and time, and a closing reversal with a real
consequence): the line counts the snoozes, clocks the throw at 7:43,
then flips the clock's job title to wall art -- and wall art's one
duty is watching, which lands the consequence on the owner.
"""

import os
from pathlib import Path

MAX_CHARS = 200

ENTRY = (
    "Nine snoozes, then you threw me at the wall at 7:43 — you promoted "
    "me to wall art, and wall art doesn't ring; it just watches you get fired."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    # The clock must speak for itself: first person, its own grievance.
    if " me " not in entry:
        raise ValueError("entry must be in the alarm clock's own voice")
    # Concrete alarm-clock detail: the snooze count and the throw time.
    # The count is spelled out, not a digit, so the grievance reads as
    # testimony rather than a log line when the judge reads it aloud.
    for detail in ("Nine snoozes", "7:43", "threw me at the wall"):
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    if entry.count("wall art") != 2:
        raise ValueError("the promotion and its duty must both name wall art")
    # The twist: promoted to wall art, so ringing is no longer its job,
    # and the consequence lands on the owner in the last three words.
    if "wall art doesn't ring" not in entry:
        raise ValueError("entry must keep the wall-art twist")
    if not entry.endswith("watches you get fired."):
        raise ValueError("entry must end on the consequence")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
