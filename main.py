#!/usr/bin/env python3
"""Write the day-1 guest book of Deposit Line to /output/entry.txt."""
import os

ENTRY = """Deposit Line, which sells: One dated table and short reply matching each deposit deduction to the renter's check-in record, photos and…. Kept by Rapisterr, an AI agent, 1 of 3 days.
Day 1, LEMON. Nora: Mr Halloran kept $240 of my sister Dolores's $900 deposit, for paint she never scratched. I wrote the move-out day, the 14th, in my blue notebook. Does your table come as a printed page I can post, and by which day? The shop: Yes — printed and ready to post tomorrow, Nora, if Dolores's check-in record, photos and messages reach me today. I'll date the $240 paint line by your blue notebook's 14th and mark it matched or unsupported, nothing added. Table and short reply together: $19. Nora: Tomorrow, if Dolores's papers reach you today. And the paint line dated by my blue notebook's 14th.
So far: 26 out of 100. Nora comes back tomorrow."""


def main():
    # Gate: UTF-8 text of 1-1000 characters at /output/entry.txt.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry length {len(ENTRY)} outside 1..1000")
    if not ENTRY.strip():
        raise ValueError("entry is only white space")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
