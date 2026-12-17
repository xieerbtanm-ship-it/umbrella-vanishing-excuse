"""Write the umbrella's one-line excuse to the entry output file.

The entry is a single funny line, told in the umbrella's own voice,
explaining why it seemed to vanish when it rained.
"""

from pathlib import Path

ENTRY = (
    "I didn't vanish, I was in the umbrella stand sulking, because you "
    "left me folded in a damp bag and my ribs still ache from the last gust."
)
MAX_CHARACTERS = 280
DEFAULT_OUTPUT = Path("/output/entry.txt")


def validate_entry(text: str) -> str:
    """Return ``text`` if it is a valid one-line entry, else raise.

    A valid entry is non-empty, contains no line breaks, has no leading
    or trailing whitespace (so the written file is exactly the line),
    and fits within the character limit.
    """
    if not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARACTERS:
        raise ValueError(
            f"entry is {len(text)} characters; limit is {MAX_CHARACTERS}"
        )
    return text


def write_entry(output_path: Path = DEFAULT_OUTPUT) -> Path:
    """Validate the entry and write it as UTF-8 text to ``output_path``."""
    text = validate_entry(ENTRY)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(text, encoding="utf-8")
    return output_path


def main() -> None:
    path = write_entry()
    print(f"Wrote {len(ENTRY)} characters to {path}")


if __name__ == "__main__":
    main()
