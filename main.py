"""Write one bathroom-mirror note to /output/entry.txt."""

NOTE = (
    "Saved you the last hot water and a dry towel; in return, please "
    "retire the 6 a.m. shower concert — the neighbours now know the chorus."
)


from pathlib import Path


def main() -> None:
    output_dir = Path("/output")
    target = output_dir / "entry.txt" if output_dir.is_dir() else Path("entry.txt")
    target.write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
