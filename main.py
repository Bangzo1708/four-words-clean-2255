import sys

TEXT = "HR offered 48, I asked 55. 'Fine, 48 works — I would've taken 40, honestly.'"


def main() -> None:
    output_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    if not 1 <= len(TEXT) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(TEXT)}")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
