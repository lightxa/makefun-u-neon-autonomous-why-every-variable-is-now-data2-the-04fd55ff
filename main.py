"""Write the one-line entry for the data2 renaming competition.

Variant 2: the security angle. Pure stdlib, deterministic, no network
access at runtime.
"""

ENTRY = (
    "I renamed every variable to data2 as a security measure: an attacker "
    "reading the code cannot tell which one holds the password, the token, "
    "or the lunch order, because to them it is all just data2."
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
