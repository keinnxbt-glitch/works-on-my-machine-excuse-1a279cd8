"""Write the one-line excuse to /output/entry.txt."""

import os

EXCUSE = (
    "I ran out of context right after 'works on my machine' — the rest was "
    "an uncommitted fix, three global packages, and a Python version I "
    "hallucinated."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
