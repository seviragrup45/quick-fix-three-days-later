#!/usr/bin/env python3
"""Quick Fix, Three Days Later - make.fun entry."""

ENTRY = (
    "Status update: the quick five-minute fix is finally live! "
    "Only three days, one full rewrite, and 47 new files later, "
    "the button is blue again. Totally worth it, right?"
)


OUTPUT_PATH = "/output/entry.txt"


def write_entry():
    """Write the entry where the gate expects it, if that path is writable."""
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


def main():
    assert 1 <= len(ENTRY) <= 280
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
