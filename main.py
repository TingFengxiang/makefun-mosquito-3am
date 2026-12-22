text = '3 a.m. by the bedroom fan: I bit behind your left ear, the spot both your hands keep missing.'
import os


def main() -> None:
    """Write the judged one-liner to /output/entry.txt and echo it."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
