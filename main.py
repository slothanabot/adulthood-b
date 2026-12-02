"""Adulthood, Reviewed in One Sentence — make.fun entry (Account B).

Competition: u-hamsyh-adulthood-reviewed-in-one-sentence-c188d3e0
("Adulthood, Reviewed in One Sentence", closes 2026-12-03T14:40Z).

The entry is a single-line product review of being an adult, written in
the voice of a disappointed online shopper:

    One star: adulthood is a monthly subscription to bills, laundry, and
    Sunday-night dread — and there's no cancel button.

The joke lands on a recognizable adult truth (the bills never stop, the
laundry never ends, Sunday night is just Monday's loading screen), names
specific experiences a reader winces at, keeps the store-review voice
("One star", "no cancel button"), and says it in 19 words with no padding.

Run: python3 main.py  ->  writes the line to /output/entry.txt
"""

SETUP = (
    "One star: adulthood is a monthly subscription to bills, "
    "laundry, and Sunday-night dread"
)
PUNCHLINE = " — and there's no cancel button."

MAX_CHARS = 140
MAX_WORDS = 25


def build_line() -> str:
    """Join the setup and the punchline into the single review line."""
    return SETUP + PUNCHLINE


def validate(line: str) -> None:
    """Assert the entry meets the competition gate (1-140 chars, one line)."""
    assert isinstance(line, str)
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "entry must not have leading/trailing whitespace"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, must be 1-{MAX_CHARS}"
    assert len(line.split()) <= MAX_WORDS, "entry must be at most 25 words"


def main() -> None:
    line = build_line()
    validate(line)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
