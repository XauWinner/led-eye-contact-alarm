"""Emit one guarded one-liner: the alarm clock's excuse.

The clock does not confess to failing; it rebuts. It woke its owner
at 7, again after the nine-minute snooze at 7:09, and again at 7:18,
and each time the owner looked it dead in the LED and chose
unemployment with eye contact. This program does exactly one
deterministic thing: it validates that line against the sealed gate
and writes it, byte for byte, to the output file the grader reads.
No network, no randomness, no clock of its own: two runs produce
identical bytes by construction.
"""

import os
import sys

# The line. The rebuttal opening ("I did wake you") is the excuse
# itself, the three timestamps are the nine-minute snooze rhythm
# every owner recognises, the LED is the concrete digital-clock
# detail, and the closing beat pairs the human cost (unemployment)
# with the impossible image (eye contact with a clock face).
LINE = (
    "I did wake you\u2014at 7, 7:09, and 7:18; you looked me dead "
    "in the LED all 3 times and chose unemployment with eye contact."
)

# Sealed gate ceiling: the entry text is 1 to 200 characters.
CHARACTER_CEILING = 200

# Where the line lands when nobody overrides the destination.
DEFAULT_DESTINATION = "/output/entry.txt"


def assert_line_is_publishable(candidate):
    """Refuse anything that is not one clean, bounded line.

    The sealed gate accepts UTF-8 text of 1 to 200 characters that
    is not only white space. This guard is stricter on purpose, so
    a future edit to the line can never slip a malformed entry past
    it: the candidate must be a non-empty string, must not be made
    only of whitespace, must carry no padding whitespace at either
    end, must contain no line breaks of either flavour and no other
    control characters (the C0 range, DEL, and the C1 range
    127-159, so no invisible control can ride along unseen), must
    fit under the character ceiling, and must encode as UTF-8.
    Anything else raises before a single byte is written, so the
    output file only ever holds a valid line.
    """
    if not isinstance(candidate, str):
        raise TypeError("the line must be text, not %r" % type(candidate))
    if not candidate or not candidate.strip():
        raise ValueError("an empty line excuses nobody")
    if candidate != candidate.strip():
        raise ValueError("the line must carry no padding whitespace")
    if "\n" in candidate or "\r" in candidate:
        raise ValueError("the line must stay on a single line")
    if any(ord(character) < 32 or 127 <= ord(character) <= 159
           for character in candidate):
        raise ValueError("the line must carry no control characters")
    if len(candidate) > CHARACTER_CEILING:
        raise ValueError(
            "line runs %d characters; ceiling is %d"
            % (len(candidate), CHARACTER_CEILING)
        )
    candidate.encode("utf-8")  # raises if the text cannot be encoded


def main():
    """Validate the line, then write it out with no trailing newline."""
    assert_line_is_publishable(LINE)
    destination = os.environ.get("ENTRY_OUTPUT") or DEFAULT_DESTINATION
    parent_folder = os.path.dirname(os.path.abspath(destination))
    os.makedirs(parent_folder, exist_ok=True)
    with open(destination, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
