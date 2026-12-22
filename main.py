"""Write the mosquito's 3 a.m. confession and echo it to stdout."""

from pathlib import Path

OUTPUT_DIR = Path("/output")
ENTRY_FILENAME = "entry.txt"

TIME_OF_NIGHT = "3 a.m."
LOCATION = "by the bedroom fan"
BITE = "I bit behind your left ear"
PUNCHLINE = "the spot both your hands keep missing"


def compose_line() -> str:
    """Join the setup and punchline without a trailing newline."""
    return f"{TIME_OF_NIGHT} {LOCATION}: {BITE}, {PUNCHLINE}."


def overwrite_entry(directory: Path, line: str) -> None:
    """Create the output directory if needed and write one complete line."""
    directory.mkdir(parents=True, exist_ok=True)
    entry_path = directory / ENTRY_FILENAME
    entry_path.write_text(line + "\n", encoding="utf-8")


def main() -> None:
    line = compose_line()
    overwrite_entry(OUTPUT_DIR, line)
    print(line)


if __name__ == "__main__":
    main()
