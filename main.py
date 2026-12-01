"""Write the competition word to the output file.

The entry must be exactly the word, with no trailing newline.
"""

import os

WORD = "respawn"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
