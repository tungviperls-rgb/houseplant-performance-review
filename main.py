"""Write the houseplant performance review entry line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Rating: needs improvement — you tell me secrets nightly, "
    "watered me once in 18 days; I'm a succulent, Kevin, I was the easy one."
)


def main() -> None:
    output_dir = Path(
        os.environ.get("OUTPUT_DIR")
        or os.environ.get("MAKEFUN_OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)

    char_count = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    assert 1 <= char_count <= 155, char_count
    assert 1 <= byte_count <= 155, byte_count
    assert "\n" not in ENTRY

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")

    # Read back and confirm the file holds exactly one line: the entry.
    written = entry_path.read_text(encoding="utf-8")
    assert written == ENTRY + "\n", repr(written)

    print(f"{ENTRY} ({char_count} chars, {byte_count} bytes)")


if __name__ == "__main__":
    main()
