"""Toddler's one-line negotiation — make.fun text entry.

One line, at most 120 characters: a toddler bargaining for two
stories. The leverage is immediate and household-sized — a dinosaur
roar loud enough to wake the baby sister who has only just fallen
asleep. The toddler grammar in "she just sleeped" keeps the voice
in the child's mouth, and the stakes land in the final clause.
"""

import os
from pathlib import Path

ENTRY = (
    "Mama, two stories or my dinosaur roar wakes baby sister "
    "— she just sleeped!"
)

MAX_CHARS = 120
EXPECTED_CHARS = 75
REQUIRED_TERMS = (
    "two stories",
    "dinosaur roar",
    "wakes baby sister",
    "she just sleeped",
)


def check(entry: str) -> None:
    assert "\n" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must not have surrounding space"
    assert len(entry) <= MAX_CHARS, f"{len(entry)} chars over {MAX_CHARS}"
    assert len(entry) == EXPECTED_CHARS, (
        f"{len(entry)} chars, expected {EXPECTED_CHARS}"
    )
    assert entry.startswith("Mama,"), "the negotiation must open on Mama"
    # The bargain: a demand, an "or", then the threatened consequence.
    demand, separator, threat = entry.partition(" or ")
    assert separator, "missing the 'or' that makes it a negotiation"
    assert "two stories" in demand, "demand must be two stories"
    assert "dinosaur roar wakes baby sister" in threat, (
        "threat must be the roar waking baby sister"
    )
    lowered = entry.lower()
    for term in REQUIRED_TERMS:
        assert term in lowered, f"missing required term: {term!r}"
    assert entry.endswith("she just sleeped!"), "closing beat changed"


def main() -> None:
    check(ENTRY)

    # If the checked-in entry.txt sits beside this file, it must match
    # the validated line exactly (single line, trailing newline).
    local_entry = Path(__file__).resolve().parent / "entry.txt"
    if local_entry.exists():
        on_disk = local_entry.read_text(encoding="utf-8")
        assert on_disk == ENTRY + "\n", "entry.txt does not match ENTRY"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {output_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
