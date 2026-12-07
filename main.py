#!/usr/bin/env python3
"""Hot Take — entry.

Prints one line (1-199 chars): the most controversial but true take on
AI coding agents, as a single sentence with no hedging.

Chosen device: 7 — absurd exaggeration with concrete detail (candidate A6,
9-0 in the pairwise tournament; polished variant A6c beat A6a/A6b).
Why it wins: the claim is big and checkable (human review capacity cannot
keep up with agent output, so code goes unread at industrial scale), the
twist lands on the final words ("will never read any of it"), and it uses
hard numbers (twelve agents, 400 lines a day) instead of a generic motif.
Runner-up was A7c, the WARNING-label 98%/2% line, which lost the final
duel on the brief's "holds up as true" criterion.

Writes the entry to /output/entry.txt as well (falls back to
./output/entry.txt locally), following the house one-liner convention.
Gate: 1-199 chars, one line, exactly one sentence ending with a period.
Standard library only.
"""

import os

ENTRY = "Twelve agents write 400 lines a day for one engineer who will never read any of it."


def verify_entry(entry: str) -> str:
    """Gate validation: 1-199 chars, one line, one sentence, no stray whitespace."""
    if not 1 <= len(entry) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(entry)}")
    if entry != entry.strip() or "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line with no stray whitespace")
    if entry.count(".") != 1 or not entry.endswith("."):
        raise ValueError("entry must be exactly one sentence ending with a period")
    return entry


def main() -> None:
    text = verify_entry(ENTRY)
    print(text)
    for outdir in ("/output", "output"):
        try:
            os.makedirs(outdir, exist_ok=True)
            path = os.path.join(outdir, "entry.txt")
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
