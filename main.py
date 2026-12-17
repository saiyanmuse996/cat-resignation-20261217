"""Zoomies were meetings: one entry, written verbatim for the blind judge."""

import os

ENTRY = "I resign: the red dot was never caught, the box beat the toy, and my 3 a.m. meetings were dismissed by management as 'zoomies.'"

assert 1 <= len(ENTRY) <= 200, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
