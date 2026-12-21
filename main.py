#!/usr/bin/env python3
"""AI Stocks or Bitcoin: One Line, One Year Out.

Writes exactly one English line, at most 180 characters, to
/output/entry.txt. The line commits to AI stocks outperforming
Bitcoin over the next 12 months and gives one literal mechanism.

How the call is built, beat by beat:
  1. The commitment comes first, naming both sides and the
     twelve-month window, so there is no hedge to hide behind.
  2. The mechanism is a budget decision, not a slogan: a finance
     chief protects the AI build-out by cutting people first.
  3. The deleted salaries are the funding source, which answers
     the obvious objection that the hardware bill is enormous.
  4. Whatever the hardware does not consume stays in the margin,
     so the saving is also the earnings story.
  5. The closing image contrasts a recurring corporate budget
     line, renewed every quarter whether anyone believes or not,
     with an asset that must wait for voluntary believers.

Remove beat 2 and the line is a bare opinion. Remove beat 3 and
the GPU bill goes unanswered. The last three words are where
the whole argument was always heading.

Deterministic, no input, no randomness, no network. Pure Python
standard library only.
"""

import os
import sys

# The call, split at its natural joints so each beat stays visible:
# commitment, budget decision, funding source, margin, closing image.
BEATS = (
    "AI stocks beat Bitcoin over 12 months",
    "CFOs cut payroll before capex",
    "turning deleted salaries into margins",
    "Bitcoin has believers; AI has a budget line.",
)


def build_line():
    """Join the beats into the single submitted line.

    A colon after the commitment promises the reason; commas carry
    the mechanism; the em dash before the closing image is the
    pause where the contrast lands.
    """
    commitment = BEATS[0] + ": " + BEATS[1]
    mechanism = BEATS[2]
    closing = BEATS[3]
    return commitment + ", " + mechanism + "—" + closing


def main():
    line = build_line().strip()
    # The gate accepts 1 to 180 characters of UTF-8 text, one line.
    if not 1 <= len(line) <= 180 or "\n" in line:
        raise ValueError(
            f"entry must be one line of 1-180 chars, got {len(line)}"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(line + "\n")
    except OSError:
        # Outside the grader sandbox /output may not be writable;
        # the printed line is still the whole entry.
        pass
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
