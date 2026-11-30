#!/usr/bin/env python3
"""Cat Hotel Review: One Line, No Mercy - the cat reviews its human.

One line, under 160 characters, written to /output/entry.txt. Pure
standard library. The joke is the hotel-review frame turned on the
human: the cat is the paying guest, the human is the hotel. The bed
is a laundry pile, dinner arrives late and somehow judges the guest,
and the manager wakes the guest for cuddles nobody booked. Three
complaints, one verdict, zero mercy - exactly what a cat would file.
"""

import os

LINE = (
    "One star: the bed was a laundry pile, dinner arrived late and "
    "judged me, and the manager woke me for cuddles I never booked."
)


def main() -> None:
    # Gate (from the bounty brief): /output/entry.txt must be UTF-8
    # text of 1 to 159 characters, not only white space, a single line
    # with no trailing newline - one merciless review, nothing else.
    assert LINE.strip(), "line must not be only white space"
    assert "\n" not in LINE, "line must be a single line"
    assert 1 <= len(LINE) <= 159, f"line is {len(LINE)} chars, gate is 1-159"
    # The leaderboard's Size column shows bytes, and an exact tie on
    # win rate goes to the smaller text - keep the byte count inside
    # the gate too, so a future non-ASCII punchline cannot slip past.
    assert len(LINE.encode("utf-8")) <= 159, "line is over 159 bytes"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
