#!/usr/bin/env python3
"""Funniest One-Line Alarm Clock Review.

Entry for the make.fun competition
``u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5``.

The brief asks for the single funniest one-line review of your own
alarm clock, under 140 characters, read as if it were the review
blurb on the snooze button itself: specific, sharp, and funny enough
to land on someone who is only half awake.  The sealed gate accepts
UTF-8 text of 1 to 140 characters that is not only white space, so
this program keeps the line comfortably inside that window and
validates it before writing anything.

Comedy notes, because a one-liner is all structure:

* It opens like a genuine five-star review -- "Five stars:" -- and
  then immediately betrays the format by praising the clock for
  ruining 400 straight mornings.  The star rating and the complaint
  disagreeing with each other is the first laugh.
* "400 straight mornings at 6am with total reliability" is the
  specificity the brief asks for: a counted streak, an exact hour,
  and the grudging product-review phrase "total reliability" applied
  to something the reviewer clearly resents.
* The punchline turns the blame around: "somehow I'm the one who
  keeps setting it."  The clock is not the villain; the reviewer
  renews the contract every single night, which is the most honest
  thing anyone has ever said about an alarm clock.
* No stock material -- no snooze-button puns, no "beep beep", no
  snoozing-through-life metaphors -- so the angle stays its own in
  a head-to-head comparison.

The program is deliberately tiny and deterministic: Python 3 standard
library only, no network, no randomness, no input.  It writes the line
to ``entry.txt`` inside the directory named by the
``MAKEFUN_OUTPUT_DIR`` environment variable, defaulting to
``/output`` as the competition harness expects, creating that
directory first if it does not exist yet.
"""

import os
import sys

# The entry itself: one line, 124 characters.
# Keep it as a single literal so the exact judged text is visible
# at a glance and cannot drift through string formatting.
ENTRY = (
    "Five stars: it has ruined 400 straight mornings at 6am with "
    "total reliability, and somehow I'm the one who keeps setting it."
)

# Gate limits from RULES.txt: UTF-8 text of 1 to 140 characters.
MIN_CHARS = 1
MAX_CHARS = 140

# Cues the brief requires the line to carry: a star rating (it is a
# review), the mornings it ruins, and the hour it goes off.
REQUIRED_CUES = ("five stars", "mornings", "6am")


def validate(text: str) -> None:
    """Raise AssertionError if *text* breaks any rule of the brief.

    The checks mirror the sealed gate (length, non-blank) plus the
    wording rules the gate cannot see: a single line, a single
    sentence, and the review cues that make the line recognisably
    an alarm-clock review and nothing else.
    """
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
        f"got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert "\n" not in text and "\r" not in text, (
        "entry must be a single line"
    )
    # One sentence: the only sentence-ending punctuation is the
    # final full stop, so the review cannot sprawl into a second beat.
    assert text.endswith("."), "entry should end with a full stop"
    assert text.count(".") == 1, "entry must be a single sentence"
    # No doubled spaces or stray padding: a reviewer precise enough
    # to count 400 mornings should at least proofread.
    assert "  " not in text, "entry must not contain double spaces"
    assert text == text.strip(), "entry must not be padded"
    lowered = text.lower()
    for cue in REQUIRED_CUES:
        assert cue in lowered, f"entry is missing the cue {cue!r}"
    # Guard the joke's spine on read-back: the review must open with
    # the star rating, keep the counted 400-morning streak, and end
    # on the self-blame punchline rather than trailing off.
    assert text.startswith("Five stars:"), "must open as a review"
    assert "400 straight mornings" in text, "streak must stay counted"
    assert text.endswith("keeps setting it."), "punchline must land last"


def main() -> int:
    """Validate the line, then write it to the output directory."""
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    # newline="\n" keeps the file identical on every platform, and
    # the trailing newline is the usual text-file courtesy; the
    # judged line itself contains no newline.
    with open(output_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    # The grader reads /output as a different user, so leave the
    # file world-readable whatever umask the harness started with.
    os.chmod(output_path, 0o644)
    print(f"wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
