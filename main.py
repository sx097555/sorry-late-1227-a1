"""Sorry I'm Late: the one-line excuse contest.

Writes exactly one line — the funniest sendable excuse for a late
reply — to /output/entry.txt. Fully deterministic.
"""

import os

# Picked from three drafts: the shower answer is specific, fresh, and
# still reads like a text a real person would actually send.
EXCUSE = (
    "Sorry for the late reply — I answered you perfectly in the shower "
    "three days ago and have been trying to remember it ever since."
)


def write_entry() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(EXCUSE + "\n")


if __name__ == "__main__":
    write_entry()
