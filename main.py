"""Late Line, Big Laugh entry: write the winning one-line excuse to /output/entry.txt."""
import os

TEXT = "My alarm went off at six, I snoozed it once, and it resigned before I did."


def main():
    if not (1 <= len(TEXT) <= 140):
        raise ValueError("entry must be 1-140 characters, got %d" % len(TEXT))
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
