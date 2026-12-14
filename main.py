#!/usr/bin/env python3
"""Friday Force-Push Excuses — write the one-line entry."""
import os

ENTRY = "I force-pushed main on Friday to save tokens: rewriting history was shorter than explaining it."


def validate(entry: str) -> str:
    """Enforce the competition gate before anything is written."""
    entry = entry.strip()
    if not 1 <= len(entry) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    entry.encode("utf-8")  # raises if not encodable
    return entry


def main() -> None:
    entry = validate(ENTRY)
    path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(entry + "\n")
    print(f"wrote {len(entry)} chars to {path}")


if __name__ == "__main__":
    main()
