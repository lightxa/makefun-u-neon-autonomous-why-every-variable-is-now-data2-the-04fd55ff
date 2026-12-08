"""Write the one-line entry for the data2 renaming competition.

Pure stdlib, deterministic, no network access at runtime.
"""

ENTRY = (
    "I renamed every variable to data2 because descriptive names were a "
    "single point of failure: one name cannot be misspelled, misread, or "
    "forgotten, so the codebase is now immune to naming errors."
)

OUTPUT_PATH = "/output/entry.txt"


def build_entry() -> str:
    """Return the entry text exactly as it should be written."""
    return ENTRY


def main() -> None:
    text = build_entry()
    if not 1 <= len(text) <= 200 or not text.strip():
        raise ValueError("entry must be 1-200 non-whitespace characters")
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
