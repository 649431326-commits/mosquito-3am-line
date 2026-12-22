"""One line from the mosquito that found you at 3 a.m."""

import os

LINE = (
    "3 a.m., hovering by your pillow: I bit your elbow, "
    "you slapped your own face. Teamwork."
)

# The bounty requires all three ingredients, named explicitly.
REQUIRED = {
    "the time (3 a.m.)": "3 a.m.",
    "a place in the room": "pillow",
    "where on the body it bit": "elbow",
}

OUTPUT_PATH = "/output/entry.txt"


def validate(line):
    assert isinstance(line, str)
    assert line == line.strip(), "line must be stripped"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 100, f"line must be 1..100 chars, got {len(line)}"
    assert line[-1] in ".!?", "line should end with terminal punctuation"
    lowered = line.lower()
    for what, token in REQUIRED.items():
        assert token in lowered, f"line must name {what}"
    return line


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"{len(line)} characters")


if __name__ == "__main__":
    main()
