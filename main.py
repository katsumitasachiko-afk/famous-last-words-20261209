"""Write the validated entry text to Make Fun's output directory."""

import os
from pathlib import Path


def load_entry(path: str | Path) -> str:
    """Read UTF-8 text verbatim and enforce the entry's content limits."""
    entry = Path(path).read_bytes().decode("utf-8")
    length = len(entry)

    if not 1 <= length <= 140:
        raise ValueError(
            f"Entry length is {length} characters; expected 1 to 140 characters."
        )
    if not entry.strip():
        raise ValueError(
            "Entry contains only whitespace; at least one non-whitespace "
            "character is required."
        )
    if entry.splitlines() != [entry]:
        raise ValueError(
            "Entry contains a line separator; exactly one line without a "
            "trailing newline is required."
        )

    return entry


def main() -> None:
    sentence_path = Path(__file__).resolve().with_name("sentence.txt")
    sentence = load_entry(sentence_path)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(sentence.encode("utf-8"))


if __name__ == "__main__":
    main()
