"""Entry program: writes the entry text to /output/entry.txt."""
import os

ENTRY = 'I still have your hoodie and I was going to give it back that Tuesday, but you laughed at my joke in the parking lot and I decided I needed one more winter to be brave.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
