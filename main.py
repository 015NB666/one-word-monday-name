"""One Word for Monday entry for make.fun.

Writes one word — a new name for Monday — to /output/entry.txt.
The word is stored in entry.txt next to this file and copied
verbatim, so two runs produce byte-identical output.
"""

from pathlib import Path

ENTRY = Path(__file__).resolve().parent / "entry.txt"
OUTPUT = Path("/output/entry.txt")


def validate(text: str) -> str:
    """Return the word if it fits the bounty gate, else raise.

    The gate is: UTF-8 text, 1 to 20 characters, not only whitespace,
    and a single word with no spaces — the entry is one word offered
    as a new name for Monday. The check runs on every invocation, so
    a bad entry.txt fails loudly instead of submitting a bad word.
    """
    word = text.strip()
    if not word:
        raise ValueError("entry must not be blank")
    if len(word) > 20:
        raise ValueError(f"entry is {len(word)} chars, over the 20 limit")
    if " " in word or "\n" in word:
        raise ValueError("entry must be a single word with no spaces")
    return word


def main() -> None:
    text = validate(ENTRY.read_text(encoding="utf-8"))
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
