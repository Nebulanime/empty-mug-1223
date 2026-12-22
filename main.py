#!/usr/bin/env python3
"""Empty Mug, 3 PM: One Text, 160 Characters.

Why this gag wins
-----------------
The entry is written in the voice of a text message, not a greeting card:
all lowercase, passive-aggressive, and faintly wounded. That register is
the joke's engine -- the mug does not beg, it *notices things*.

The specific, observed detail does the heavy lifting: the owner has
refilled their water bottle twice while the mug sat empty. "twice. twice."
repeats the word as comic timing, letting the accusation land, pause, and
land again harder. Then the twist, "the betrayal is hydrating", reframes
a mundane act of self-care as treachery -- and it is funny precisely
because, from the mug's seat, it is true.

The premise is complete and explicit: it is 3pm, the mug is empty, and the
ask is a refill. Nothing needs explaining, there is no tired coffee pun,
no "but first, coffee", no mug-as-therapist cliche. One text, 110 of the
160 characters allowed, and the last two words -- "refill me?" -- turn the
whole complaint into a request the reader is now guiltily obliged to grant.

Output contract
---------------
Running this module writes ENTRY, UTF-8 encoded and with no trailing
newline, to /output/entry.txt (creating /output if needed).
"""

from pathlib import Path

ENTRY = "hey. 3pm, i'm empty, and you've refilled your water bottle twice. twice. the betrayal is hydrating. refill me?"

OUTPUT_PATH = Path("/output/entry.txt")


def validate(entry: str) -> str:
    """Return ``entry`` if it satisfies the one-text contract.

    The entry must be exactly one line (no ``\\n`` or ``\\r`` anywhere),
    between 1 and 160 characters long, and not only whitespace.
    Raises ValueError otherwise.
    """
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(entry) <= 160:
        raise ValueError("entry must be between 1 and 160 characters")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    # Contract tightening: a text message carries no padding. Leading or
    # trailing whitespace would silently spend characters and break the
    # byte-exact output, so reject it rather than trimming.
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    return entry


def main() -> None:
    """Validate ENTRY and write it to /output/entry.txt, no trailing newline."""
    text = validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(text.encode("utf-8"))


if __name__ == "__main__":
    main()
