"""Entry program: writes the entry text to /output/entry.txt."""
import os

ENTRY = "Sorry, I read your text, composed a perfect reply in my head, and my brain filed it under 'sent' - it has been confidently waiting for your response ever since."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
