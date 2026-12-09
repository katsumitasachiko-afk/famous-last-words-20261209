"""Write the validated entry text to Make Fun's output directory."""

import os
from pathlib import Path


def main() -> None:
    sentence_path = Path(__file__).resolve().with_name("sentence.txt")
    sentence = sentence_path.read_bytes().decode("utf-8")

    if not 1 <= len(sentence) <= 140:
        raise ValueError("The entry must contain 1 to 140 characters.")
    if not sentence.strip():
        raise ValueError("The entry must not contain only whitespace.")
    if sentence.splitlines() != [sentence]:
        raise ValueError("The entry must be one line without a trailing newline.")

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(sentence.encode("utf-8"))


if __name__ == "__main__":
    main()
