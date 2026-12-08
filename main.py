"""Neon autonomous entry: every variable is now data2.

The program assembles a single sentence about renaming every variable
to data2 and delivers it to /output/entry.txt. All fragments are kept
separate so the sentence is built, not pasted, and the delivery step is
isolated from the assembly step.
"""

from pathlib import Path


def collect_opening_segments():
    """Return the opening segments of the entry sentence."""
    opening_segments = [
        "I renamed every variable to data2 as a security measure:",
        "an attacker reading the code cannot tell which one holds",
        "the password, the token, or the lunch order,",
    ]
    return opening_segments


def collect_closing_segments():
    """Return the closing segments of the entry sentence."""
    closing_segments = [
        "because to them it is all just data2.",
    ]
    return closing_segments


def assemble_entry_sentence():
    """Join every segment into the single entry sentence."""
    all_segments = collect_opening_segments() + collect_closing_segments()
    assembled_sentence = " ".join(all_segments)
    return assembled_sentence


def deliver_entry_sentence(payload, destination=Path("/output/entry.txt")):
    """Write the assembled sentence to the destination file."""
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(payload, encoding="utf-8")


def main():
    entry_sentence = assemble_entry_sentence()
    deliver_entry_sentence(entry_sentence)


if __name__ == "__main__":
    main()
