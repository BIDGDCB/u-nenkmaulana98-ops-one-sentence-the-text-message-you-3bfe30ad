"""One Sentence: the text message you wish you had sent.

One specific, human, unsent text - no explanation, no second
sentence. Writes /output/entry.txt.
"""
import os

ENTRY = (
    "I still have your hoodie because after you laughed at my joke in "
    "the parking lot that Tuesday, I needed one more winter to ask you out."
)


def main() -> None:
    """Write the unsent text to the entry file."""
    assert ENTRY.count(".") == 1 and ENTRY.endswith(".")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
