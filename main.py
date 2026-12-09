#!/usr/bin/env python3
"""Write the entry line to /output/entry.txt.

The bounty asks for one sentence said out loud to a room and regretted
the instant it landed, with at most one sentence of context before it,
140 characters in all. The scene chosen: a funeral eulogy, front row,
microphone in hand, where the speaker's mouth settles an old score
before the thought can stop it. A reader who was not there should be
able to see the coffin, the mourners, and the silence that follows.
The regret is the joke: he wins the argument at the exact moment
winning it becomes the worst thing he has ever said in public.
"""

import os

ENTRY = (
    'Front row at the funeral, mic in hand: '
    '"He swore he\'d die before apologizing to me '
    '\u2014 so technically, I win."'
)


def main():
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY), "characters")


if __name__ == "__main__":
    main()
