#!/usr/bin/env python3
"""Write the 47 Tabs, One Typo entry (v13r3) to /output/entry.txt.

Deterministic: no network, no randomness, no wall clock. The line is
embedded in this program and written byte-for-byte on every run, with no
trailing newline. The line is 179 characters: one sentence, 47 tabs,
one typo.
Entry: variant v13r3, winner of the 16-variant pairwise tournament.
Absolute judge panel R3 was SPLIT 1-1 (NVIDIA NIM LAYAK, Groq PERBAIKI
on a disputed reading of the criteria) and the panel stopped under the
stop rule, so this entry is technically ready but NOT panel-approved.
Revised after panel R2: tab 22/23 verbs made procedural ("flagged").
"""

import os

ENTRY = "I logged 47 tabs to cross-check one typo: tab 22 flagged the letter valid, tab 23 flagged it invalid, and tab 47 filed the verdict: the letter is guilty, and now it supervises me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
