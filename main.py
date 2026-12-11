"""Write the make.fun entry text to entry.txt.

Entry: Write the Letter a Friend Needs After Their First Crypto Mistake
(https://make.fun/bounty/u-anhtan7d123-write-the-letter-a-friend-needs-after-db90778b)

The entry is a single short letter to a friend after their first crypto
mistake: 655 characters, under the 700 character cap. It names how the
mistake feels, passes on one honest lesson, and leaves the friend steadier.
"""

import os

ENTRY = """Hey, I heard. I know that hollow, sick feeling — the one where you keep refreshing the screen hoping the number changes. I've been there, and it stings because it wasn't just money, it was the hope you put into it. Here's the one thing I wish someone had told me: never put in more than you can lose without changing your life. That's the whole rule. The money's gone, but the lesson is yours to keep, and it's worth more than the trade was. You're not stupid — you're learning, the expensive way. Take a breath, step away from the charts for a bit, and when you're ready, start small and start honest. I'm here, and I believe you'll be smarter next time."""


def emit() -> None:
    """Write ENTRY (plus a trailing newline) to entry.txt.

    The output is deterministic: the same bytes on every run, so two runs
    into different directories produce byte-identical entry.txt files.
    """
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    emit()
