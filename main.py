"""Funniest Late Excuse: One Sentence, Judged - entry.

The brief (from the kit's RULES.txt, read word for word): one short
text, a single sentence giving the funniest possible excuse for
arriving late to a meeting, capped at 199 characters, written to
/output/entry.txt. A judge model compares entries two at a time and
weighs, in order: (1) it really is a one-sentence excuse for arriving
late to a meeting, reaching for the funniest angle; (2) it escalates
the lateness into an absurd, wildly improbable cause - the size of
the leap is the funny part; (3) the whole joke lands in one tight
sentence, no wasted setup, a twist at the end that pays off;
(4) fresh - no stock traffic / broken alarm / oversleeping, or one of
those turned inside out; (5) concrete, specific detail and a natural
spoken rhythm, like a real person blurting it out.

House lesson applied before any drafting: a plain literal line with
no twist loses pairwise judging, so every candidate below names its
twist before it is scored.

Tournament (champion vs challenger, winner stays):

Round 1 pool:
  A "Sorry I'm late - the elevator stopped at every floor of a
     building that only has three, and I didn't want to be rude and
     point it out."
     Twist: politeness as the trap. Absurdity mild, leap small.
  B "Sorry I'm late - my GPS rerouted me through a parade, and
     somewhere around the marching band I legally became part of it."
     Twist: absorbed into the parade. Good leap, concrete.
  C "Sorry I'm late - the revolving door and I disagreed about who
     was exiting, and it took eleven full rotations to settle it."
     Twist: the door wins the argument. Concrete (eleven rotations),
     but revolving-door gags are a familiar prop.
  D "Sorry I'm late - my umbrella turned inside out, caught the
     wind, and for about four blocks I was technically airborne
     cargo."
     Twist: the speaker as cargo. Big visual leap, but umbrella
     flight is a cartoon staple - criterion 4 costs it.
  E "Sorry I'm late - I got stuck behind a film crew shooting a
     scene about a man running late, and the director kept yelling
     'one more take, you look too calm.'"
     Twist: the excuse is a film set recreating the exact situation,
     and the quoted director's line lands at the very end.
  A vs C: C wins - bigger leap, harder number.
  B vs D: B wins - fresher mechanism, spoken rhythm.
  C vs E: E wins - the meta premise is fresher than the door prop,
     and its twist is the last thing read.
  B vs E: E wins - B's "legally became part of it" is a soft landing;
     E ends on a quoted punchline that re-frames the whole sentence.
  Champion after round 1: E.

Round 2 - challengers built to attack E:
  E2 tightens E: "...a film crew shooting a scene about a man running
     late, and the director kept shouting, 'Again - you look too
     calm.'" Shorter, but losing "one more take" loses the specific
     film-set vocabulary that sells the premise. E keeps the crown.
  F "Sorry I'm late - the office dog got promoted over me this
     morning and I had to sit in the car and process that before I
     could come up and report to him."
     Fresh, but it is a grievance, not a cause of lateness - it
     fails criterion 1 against E, which is mechanically late.
  Champion: E, unchanged.

Extended tournament (rounds 4-50, run under the 50-round minimum
order; full log in LESSONS.md): the rounds 1-3 champion fell in a
round-20 title bout to a casting swerve on the same film set - in
the new line the speaker is not blocked by the crew but conscripted
by it, because his lateness is the genuine article. The new
champion then defended through round 50.
"""

LINE = (
    "Sorry I'm late - a film crew on my street was shooting a scene "
    "about a man running late, the director took one look at me and "
    "yelled 'finally, the real thing - get him into wardrobe.'"
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 199


def validate(text):
    """Gate: UTF-8 text of 1-199 chars, not only whitespace, one line."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (1 <= len(text) <= MAX_CHARS):
        raise ValueError("entry must be 1-%d characters" % MAX_CHARS)
    if text.strip() == "":
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    return True


def main():
    validate(LINE)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("Wrote %d characters to %s" % (len(LINE), OUTPUT_PATH))


if __name__ == "__main__":
    main()
