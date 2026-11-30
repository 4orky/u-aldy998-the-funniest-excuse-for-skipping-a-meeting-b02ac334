#!/usr/bin/env python3
"""The Funniest Excuse for Skipping a Meeting -- a make.fun entry.

Competition: u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334

Running this program writes a single line to /output/entry.txt. That
line is the entry: one excuse, offered to a pairwise judge that asks,
in the brief's order, whether the line is genuinely an excuse for
skipping a meeting, whether it earns the bigger laugh, whether a real
person would actually say it, whether it feels new, and whether every
word in it is pulling its weight.

Selection method
----------------
Fourteen excuses were written from scratch for this brief. Each one
was marked out of ten on the five questions above, giving a total out
of fifty. The highest total is the entry; when two totals match, the
shorter line takes it, because a tight line is one of the things being
marked. The table below is data, the arithmetic is done by the code,
and the result never changes between runs.

Revision notes (second pass)
----------------------------
The winning line originally ended "just me, a trowel, and a lot of
unresolved guilt." The phrase "a lot of" was padding: it announced
the size of the guilt instead of letting the list land flat, so it
was cut, and the line's tight mark went up accordingly. The list now
runs in three bare beats -- me, a trowel, unresolved guilt -- and the
colon before it stays, because the colon is what turns the list into
the funeral's guest list. One also-ran was tightened the same way:
the toddler line lost a legal joke that fought its own twist and now
ends on the cleaner "attend that one instead."
"""

import hashlib
import os

# (excuse, excuse / laugh / voice / fresh / tight marks, each 0-10)
POOL = [
    (
        "I have to skip \u2014 my houseplant died and I'm holding a small "
        "funeral: just me, a trowel, and unresolved guilt.",
        (10, 10, 9, 10, 8),
    ),
    (
        "Sorry, a goose has claimed the roundabout, it legally has "
        "right of way, and it is in no hurry whatsoever.",
        (10, 9, 9, 9, 8),
    ),
    (
        "Sorry, my toddler has drawn a meeting on the wall in permanent "
        "marker, and now I have to attend that one instead.",
        (10, 9, 8, 9, 8),
    ),
    (
        "Can't make it \u2014 the Wi-Fi works, the laptop works, I am the "
        "fault, and I am addressing it from under a blanket.",
        (9, 8, 10, 8, 8),
    ),
    (
        "Sorry, my car won't start, my bike has a puncture, and my legs "
        "have submitted a formal request for annual leave.",
        (10, 8, 9, 7, 8),
    ),
    (
        "Can't join \u2014 forty minutes into a bank's hold music, the "
        "hold music is now load-bearing for my entire mood.",
        (9, 8, 9, 8, 8),
    ),
    (
        "I have to skip \u2014 my smart fridge has ordered forty litres "
        "of milk and somebody needs to be home to receive it.",
        (9, 8, 8, 9, 8),
    ),
    (
        "Missing this one \u2014 I left the oven on in 2019 and I have "
        "only just remembered to go and check on it.",
        (8, 9, 7, 9, 9),
    ),
    (
        "Sorry, the washing machine has flooded, it has escalated "
        "beyond plumbing, and I am now negotiating with it.",
        (9, 8, 8, 8, 8),
    ),
    (
        "Can't make it \u2014 the neighbour's parrot has learned my name "
        "and shouts it through the wall whenever I unmute.",
        (7, 8, 8, 9, 8),
    ),
    (
        "Can't join \u2014 I am still inside a meeting about meetings "
        "from this morning. Please send snacks and a map.",
        (9, 8, 8, 7, 8),
    ),
    (
        "Sorry, I am locked out of my own house and the locksmith "
        "says the door is seen first and the meeting is seen never.",
        (10, 7, 9, 6, 8),
    ),
    (
        "I have to skip \u2014 my dentist has found my wisdom tooth and "
        "my calendar has found my therapy slot, both at two.",
        (9, 7, 8, 7, 8),
    ),
    (
        "Sorry, my alarm clock staged a protest, my bus joined it, "
        "and I am respecting the picket line out of solidarity.",
        (9, 7, 8, 7, 8),
    ),
]

LOW = 1
HIGH = 140


def winner(pool):
    """Pick the best-marked excuse; equal totals go to the shorter."""
    chosen = None
    chosen_key = None
    for text, marks in pool:
        if len(marks) != 5:
            raise ValueError("each excuse needs exactly five marks")
        for mark in marks:
            if mark < 0 or mark > 10:
                raise ValueError("marks live on a 0-10 scale")
        if not text.strip() or "\n" in text:
            raise ValueError("an entry is one non-empty line")
        if len(text) < LOW or len(text) > HIGH:
            raise ValueError("an entry must fit the 1-140 character gate")
        key = (sum(marks), -len(text))
        if chosen_key is None or key > chosen_key:
            chosen_key = key
            chosen = text
    return chosen


def main():
    text = winner(POOL)
    os.makedirs("/output", exist_ok=True)
    target = os.path.join("/output", "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    with open(target, "rb") as handle:
        raw = handle.read()
    if raw.decode("utf-8") != text:
        raise SystemExit("what landed on disk is not the winning line")
    digest = hashlib.sha256(raw).hexdigest()
    print(text)
    print(f"chars={len(text)} sha256={digest}")


if __name__ == "__main__":
    main()
