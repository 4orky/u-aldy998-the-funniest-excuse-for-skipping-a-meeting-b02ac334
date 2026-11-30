#!/usr/bin/env python3
"""make.fun bounty entry: The Funniest Excuse for Skipping a Meeting.

Slug: u-aldy998-the-funniest-excuse-for-skipping-a-meeting-b02ac334

The program writes exactly one line to /output/entry.txt: the funniest
excuse for skipping a meeting. The gate allows 1-140 characters of
non-whitespace UTF-8 text. A judge model then compares the lines two at
a time, weighing, in the brief's own order:

  1. Is it really an excuse for skipping a meeting?
  2. Does it get the bigger laugh -- surprising, and earned?
  3. Does it sound like something a person would really say?
  4. Does it feel fresh?
  5. Does it land in one tight line, with no wasted words?

How the line was chosen
------------------------
Thirteen original lines were drafted by hand against that brief and
scored 0-10 on each of the five criteria above, in the brief's own
order. Highest total wins; a tie goes to the shorter line. The pick is
deterministic, so every run writes the same bytes.

Second pass (a real revision, not a polish lap)
-----------------------------------------------
The winning line first read "...just me, a trowel, and a lot of
unresolved guilt." The words "a lot of" were filler padding a punchline
that is funnier flat, so they were cut: "just me, a trowel, and
unresolved guilt" is three beats, and the deadpan lands harder because
nothing around it is trying. The colon after "funeral" was also weighed
against a comma: the colon stays, because it turns what follows into
the funeral's guest list, which is the joke.
"""

# Each entry: (line, (excuse, laugh, voice, fresh, tight)), each 0-10.
CANDIDATES = [
    (
        "I have to skip \u2014 my houseplant died and I'm holding a small "
        "funeral: just me, a trowel, and unresolved guilt.",
        (10, 10, 9, 10, 8),
        # 47. Opens as a plain excuse, then the funeral escalates in three
        # beats -- me, a trowel, unresolved guilt -- and the smallest true
        # detail (the trowel) does the work. Nothing in it is a retread.
    ),
    (
        "Sorry, I'm stuck behind a goose at a roundabout and it has right "
        "of way, a death wish, and no respect for my schedule.",
        (10, 9, 9, 9, 8),
        # 45. A traffic jam with one goose in it: surprising, specific, and
        # it sounds exactly like a text someone would actually send.
    ),
    (
        "Sorry, my toddler drew a meeting on the wall in permanent marker, "
        "and now I have to attend that one instead.",
        (10, 9, 8, 9, 8),
        # 44. "Attend that one instead" is a clean twist, and permanent
        # marker is the detail that makes it believable.
    ),
    (
        "Can't make it \u2014 my Wi-Fi is fine, my laptop is fine, I am the "
        "problem, and I am currently hiding under a blanket.",
        (9, 8, 10, 8, 9),
        # 44. The most honest voice of the set, but hiding under a blanket
        # is a confession more than a reason, so it loses on criterion 1.
    ),
    (
        "Sorry, my car won't start, my bike has a flat, and my legs have "
        "officially filed for annual leave.",
        (10, 8, 9, 7, 8),
        # 42. The third item rescues the first two, but "car won't start"
        # is the oldest excuse in the book and the judge has heard it.
    ),
    (
        "Can't join \u2014 I've been on hold with my bank for 40 minutes "
        "and the hold music is now my whole personality.",
        (9, 8, 9, 8, 8),
        # 42. Strong voice, weak excuse: being on hold does not actually
        # stop anyone joining a meeting.
    ),
    (
        "I have to skip \u2014 my smart fridge ordered 40 litres of milk "
        "and someone has to be home to answer for it.",
        (9, 8, 8, 9, 8),
        # 42. Absurd and fresh, but "answer for it" is doing a lot of work
        # and the laugh is thinner than the funeral's.
    ),
    (
        "Missing this one \u2014 I left the oven on in 2019 and I really "
        "should go and check.",
        (8, 9, 7, 9, 9),
        # 42. The time gap is the whole joke; as an excuse it is openly
        # not a reason, and nobody would really say it.
    ),
    (
        "Sorry, my washing machine is mid-flood, it has chosen violence, "
        "and frankly so have I.",
        (9, 8, 8, 8, 9),
        # 42. Tight and punchy, but "chosen violence" is borrowed internet
        # phrasing, so it loses on fresh.
    ),
    (
        "Can't make it \u2014 my neighbour's parrot learned my name and it "
        "won't stop shouting it through the wall during calls.",
        (7, 8, 8, 9, 8),
        # 40. Funny image, but a shouting parrot is a mute-button problem,
        # not a reason to skip the meeting.
    ),
    (
        "Can't join \u2014 I got stuck in a meeting about meetings and I'm "
        "still in there. Send snacks.",
        (9, 8, 8, 7, 9),
        # 41. Meta and tight, but "stuck in another meeting" is a known
        # excuse family and the judge will have seen it.
    ),
    (
        "Sorry, I'm locked out of my own house and the locksmith says the "
        "door comes first and the meeting comes never.",
        (10, 7, 9, 6, 8),
        # 40. "The meeting comes never" is a good line, but being locked
        # out is a familiar excuse and the laugh is mild.
    ),
    (
        "I have to skip \u2014 my dentist found my wisdom tooth and my "
        "calendar found my therapy appointment, both today.",
        (9, 7, 8, 7, 8),
        # 39. Two appointments colliding is a real reason, but the dentist
        # appointment is a cliche and the pairing never quite pops.
    ),
]

GATE_MIN = 1
GATE_MAX = 140


def choose(candidates):
    """Return the highest-scoring line; ties go to the shorter line."""
    best_line = None
    best_key = None
    for line, scores in candidates:
        if len(scores) != 5:
            raise ValueError(f"candidate needs 5 criterion scores: {line!r}")
        if not all(0 <= s <= 10 for s in scores):
            raise ValueError(f"score out of range 0-10: {line!r}")
        if not line.strip():
            raise ValueError("candidate is blank")
        if not GATE_MIN <= len(line) <= GATE_MAX:
            raise ValueError(
                f"candidate fails the 1-140 gate ({len(line)} chars): {line!r}"
            )
        if "\n" in line:
            raise ValueError(f"candidate is not one line: {line!r}")
        key = (sum(scores), -len(line))
        if best_key is None or key > best_key:
            best_key = key
            best_line = line
    return best_line


def main():
    import hashlib
    import os

    line = choose(CANDIDATES)
    digest = hashlib.sha256(line.encode("utf-8")).hexdigest()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line)
    # Read back what landed on disk and prove it is the chosen line:
    # same SHA-256, same text, one line, inside the 1-140 gate. A
    # mismatch fails loudly instead of submitting a wrong entry.
    with open("/output/entry.txt", "rb") as handle:
        raw = handle.read()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise SystemExit("entry.txt SHA-256 mismatch -- write was corrupted")
    written = raw.decode("utf-8")
    if written != line:
        raise SystemExit("entry.txt differs from the chosen line")
    if "\n" in written:
        raise SystemExit("entry must be a single line")
    if not GATE_MIN <= len(written) <= GATE_MAX:
        raise SystemExit(f"entry over gate: {len(written)} chars")
    print(f"{line} ({len(written)} chars, sha256 {digest[:16]}...)")


if __name__ == "__main__":
    main()
