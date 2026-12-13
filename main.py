from pathlib import Path

OPENING = (
    "3:07 a.m.: he opened me, stared past the leftovers, "
    "ate shredded cheese from the bag like a raccoon with a mortgage"
)
WHISPER = "and whispered, 'We tell no one.'"
ENTRY = ", ".join((OPENING, WHISPER))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
