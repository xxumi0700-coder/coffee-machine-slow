"""One-line excuse from a slow Monday coffee machine."""

import os

ENTRY = "Please bear with me; I too needed a moment after seeing your face before coffee."


def main() -> None:
    print(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
