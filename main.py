#!/usr/bin/env python3
"""
The Funniest One-Line Excuse for Forgetting a Birthday
========================================================

Entry
-----
I remembered Maya's 30th for 11 straight days, bought a $42 cake at 6:12, then hid it so well I found it on day 12, behind the laundry.

Character count: 135 characters (limit: 200; target band: 110-160).

Design note
-----------
This entry was written from scratch for a one-line excuse contest.
The brief is narrow on purpose: exactly one line, no more than 200
characters, written to /output/entry.txt.  That constraint shapes
every choice below.  There is no room for a setup paragraph, a
second character arc, or an explanatory tail, so the sentence has
to carry its scene, its confession, and its reversal by itself.

Winner-style observations applied here
-------------------------------------
Recent winning one-liners tend to share a small set of habits, and
this draft deliberately follows them without copying any wording:

1. Length in the low-to-mid hundreds.  Lines around 110-145
   characters feel complete without dragging.  Much shorter and
   the scene is only a premise; much longer and the reader can
   feel the writer explaining the joke before it lands.
2. A named person.  "Maya" is more concrete than "my friend" or
   "someone", and a name lets the reader picture one specific
   disappointed person rather than a generic birthday.
3. Specific numbers, props, and moments.  A number the reader
   can count, a prop they can see, or a clock time they can
   picture does more work than an adjective like "really" or
   "very".  The final line carries four of them: 11 days, a
   $42 cake, 6:12, and day 12.
4. One concrete scene.  The whole line should play as a single
   short film clip: remembering, buying, hiding, forgetting.
   If a second location or a second mishap appears, the line
   starts to read like a list instead of a moment.
5. The reversal saved for the last few words.  The funniest
   information should arrive as late as possible, ideally in
   the final phrase, so the sentence re-reads differently the
   instant it ends.
6. Self-deprecating confession over blame.  The speaker is the
   problem.  Blaming a calendar app, traffic, or the birthday
   person reads defensive; admitting a foolish, well-meant
   failure reads like a confession the reader can forgive and
   laugh at.
7. One gag only.  No stacked jokes, no pun plus slapstick plus
   wordplay.  A single clear turn is easier to remember and to
   quote, which matters in a contest judged at a glance.
8. No explaining clause.  The line must not end with a reason
   the joke is funny, a moral, or a "because" that repeats the
   premise.  Once the image lands, stop.
9. No generic technology jokes.  "My phone died", "the reminder
   did not sync", and similar stock excuses could belong to
   anyone, in any year, for any occasion.  Specificity is what
   separates an entry from a greeting-card line.

Construction, beat by beat
--------------------------
Beat 1 -- "I remembered Maya's 30th for 11 straight days"
    Establishes good intentions with a countable span.  Eleven
    days is oddly precise, which makes it feel confessed rather
    than invented, and "30th" gives the birthday real weight.
    Effort followed by failure is the engine of the line.

Beat 2 -- "bought a $42 cake at 6:12"
    A visible prop with a price and a clock time.  A cake can
    be carried, hidden, and found in a way "a gift" cannot;
    $42 makes the loss sting, and 6:12 sounds like a receipt
    the speaker is still staring at.

Beat 3 -- "then hid it so well"
    The turn begins.  Hiding is a kind, surprise-party impulse,
    so the mistake grows out of trying harder, not out of not
    caring.  "So well" quietly promises the speaker will be
    defeated by their own competence.

Beat 4 -- "I found it on day 12, behind the laundry"
    The reversal, saved for the last few words.  Day 12 answers
    the 11 straight days from beat 1: one day too late, counted
    in the speaker's own system.  "Behind the laundry" is the
    final image -- a $42 birthday cake demoted to a hiding spot
    next to dirty clothes -- and the sentence stops there, with
    no clause explaining why that is funny or how Maya reacted.

Rejected angles
---------------
- Blaming a dead phone or a missed notification: too generic,
  and it lets the speaker off the hook instead of confessing.
- Pretending the birthday was a surprise party that never
  happened: needs too much explanation to fit one line.
- A pun on "cake", "slice", or "icing": wordplay would replace
  the scene instead of completing it, and the contest rewards
  a moment more than a pun.
- Listing three separate excuses: reads as padding, splits the
  reader's attention, and leaves no single image behind.
- Making Maya angry or cruel in reply: shifts sympathy away
  from the confession and adds a second character's joke.
- A long apology with several clauses: sincere, but sincerity
  without a final turn is not an entry, it is a text message.

How the line was revised
------------------------
The first draft remembered the birthday "all week" and found
the cake "the next day": correct shape, no specifics.  The
first revision replaced those vague spans with countable
detail -- 11 straight days, a $42 cake, bought at 6:12 -- so
the confession sounded like it came from a real receipt and
a real calendar.  The second revision fixed the ending:
"the next morning" only reported a time, so it became "day
12, behind the laundry", which mirrors the opening count,
lands one day too late, and leaves the reader with a picture
instead of a timestamp.  After each revision the characters
were recounted (118, then 127, then a final 135, inside the
110-160 target and under the 200 limit) and the quoted line
in this docstring and in README.md was updated so all three
places match character for character.

Output behaviour
----------------
write_entry() tries /output/entry.txt first, which is where
the contest expects the file, and falls back to ./entry.txt
when /output is not available, such as during a local run.
The file contains exactly one line.  main() prints the path
that was written and the line itself, so a local run can be
checked at a glance without opening the output file.
"""

from pathlib import Path

# The single contest line.  Keep this identical to the line
# quoted in the module docstring above and in README.md.
LINE = "I remembered Maya's 30th for 11 straight days, bought a $42 cake at 6:12, then hid it so well I found it on day 12, behind the laundry."


def write_entry() -> Path:
    """Write LINE as exactly one line and return the path used.

    The contest path is /output/entry.txt.  If that directory
    does not exist or is not writable (for example, when running
    locally), fall back to ./entry.txt in the current directory
    instead of failing.
    """
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(LINE + "\n", encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(LINE + "\n", encoding="utf-8")
        return fallback


def main() -> None:
    """Write the entry and print where it went, plus the line."""
    path = write_entry()
    print(path)
    print(LINE)


if __name__ == "__main__":
    main()
