"""One-line Yelp review entry writer for make.fun."""

import os

ENTRY = (
    "1 star: fourth packet this week, boiled at 2:11 in the only clean "
    "thing left — the kettle — over a rent reminder. Sir, I was the "
    "backup plan, not the budget."
)


def write_entry(text):
    """Write the entry to the primary output path, else a local fallback."""
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return path
        except OSError:
            continue
    raise OSError("no writable output directory")


def main():
    assert 1 <= len(ENTRY) <= 199, f"entry length {len(ENTRY)} out of range"
    write_entry(ENTRY)
    print(ENTRY)
    print(f"chars={len(ENTRY)} words={len(ENTRY.split())}")


if __name__ == "__main__":
    main()
