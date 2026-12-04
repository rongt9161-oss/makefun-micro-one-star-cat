"""Entry for the make.fun bounty: One-Star Review, Written by the Cat.

Writes the entry text to /output/entry.txt.
"""
import os

ENTRY = "One star. He types all day, produces no food, and calls the warm keyboard a 'workstation.'"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
