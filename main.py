"""A thirsty houseplant counts its owner's footsteps past the tap."""

from pathlib import Path


ENTRY = "The tap is three steps away. I have counted your footsteps past it: forty-one, and not one stopped."


def main():
    character_count = len(ENTRY)
    word_count = len(ENTRY.split())
    if not 1 <= character_count <= 140:
        raise SystemExit("Entry must contain 1 to 140 characters.")
    if ENTRY != ENTRY.strip():
        raise SystemExit("Entry must have no leading or trailing whitespace.")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("Entry must be a single line.")
    if word_count > 20:
        raise SystemExit("Entry must contain at most 20 words.")
    if "  " in ENTRY or "\t" in ENTRY:
        raise SystemExit("Entry must use single spaces between words.")

    expected = ENTRY.encode("utf-8")
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_bytes(expected)
    if output_file.read_bytes() != expected:
        raise SystemExit("Output bytes differ from ENTRY.")

    print(
        f"Verified /output/entry.txt: {len(expected)} bytes, "
        f"{word_count} words, {character_count} characters."
    )


if __name__ == '__main__':
    main()
