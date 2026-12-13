#!/usr/bin/env python3
"""One Line: The Funniest Excuse for Being Late.

Writes exactly one line to /output/entry.txt.
Gate: UTF-8 text, 1 to 200 characters, not only whitespace.
"""

import os

# Candidates drafted for this entry, judged against the brief:
# one joke that lands in two seconds, specific and absurd over generic,
# an excuse nobody would dare say out loud, delivered deadpan, short.
CANDIDATES = [
    "My alarm clock filed for divorce and took the snooze button in the settlement.",
    "I was on time in a different timezone and decided to respect that.",
    "My GPS said 'recalculating' with such disappointment I had to pull over and apologize.",
    "I got stuck behind a man teaching his parrot to drive, and the parrot was doing so well I stayed to watch.",
    "My houseplant staged an intervention about my screen time and I could not leave mid-speech.",
    "I spent twenty minutes convincing my reflection to come to work instead. It refused. Again.",
    "The elevator stopped on every floor out of spite, including floors that do not exist.",
    "I followed my dreams this morning and they took me back to bed.",
    "My car would not start until I apologized for the things I said during traffic yesterday.",
    "I was held hostage by a very persuasive blanket.",
]

# The parrot line wins: concrete scene, absurd reason, deadpan confession
# that staying to watch was a choice. Two beats read faster than one long
# clause, so the final line splits the setup from the confession.
LINE = (
    "I got stuck behind a man teaching his parrot to drive. "
    "The parrot was doing great, so I stayed to watch."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
