"""Write one brutally honest restart-required popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required to install updates. Yes, I see your 40 unsaved tabs "
    "and half-typed email. No, 'Remind me later' was never real "
    "\u2014 it was just me being polite before restarting anyway."
)


def validate(line: str) -> str:
    """Hold the line to the gate: 1-199 characters, one line, not blank."""
    assert 1 <= len(line) <= 199, "entry must be 1-199 characters"
    assert "\n" not in line, "entry must be exactly one line"
    assert line.strip(), "entry must not be only white space"
    assert line == line.strip(), "entry must not pad the popup with spaces"
    return line


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
