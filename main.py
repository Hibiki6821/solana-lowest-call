import os

TEXT = "SOL's next-24h low: $57.85. Seven lower highs say the flush isn't done; the print comes on a stop-hunt through $58.50, aiming at the Dec 6 wick, $56.49."


def main():
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
