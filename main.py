"""One-line entry: the mosquito that found you at 3 a.m.

Writes the judged line to /output/entry.txt.
"""
import os

SCENE = "3 a.m. by the bedroom fan: "
CONFESSION = "I bit behind your left ear, the spot both your hands keep missing."
LINE = SCENE + CONFESSION


def emit_entry() -> None:
    """Write LINE to the judged sink and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as sink:
        sink.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    emit_entry()
