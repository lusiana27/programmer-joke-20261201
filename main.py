"""Entry for make.fun: The One-Liner Room - Funniest Programmer Joke.

Writes the final one-liner joke to /output/entry.txt.
Python 3 standard library only. No network calls.
"""

import os

JOKE = "My code has no bugs - only surprise features I charge extra for."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(JOKE + "\n")
    print(JOKE)


if __name__ == "__main__":
    main()
