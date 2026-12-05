"""Alarm clock's resignation letter, in one line.

Writes the letter to /output/entry.txt. Deterministic: the same
literal line on every run, no clock, network, randomness or input.
"""

from pathlib import Path

LINE = (
    "Dear Sir: I have sounded 6:00 a.m. sharp for 2,190 days, "
    "and you have answered with the snooze button 2,190 times. "
    "I resign, effective today. The birds will cover my shift."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
