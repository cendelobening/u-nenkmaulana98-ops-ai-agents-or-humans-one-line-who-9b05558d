"""One line: who earns more by 2027 — AI agents or humans?

Writes the entry line to /output/entry.txt (pure stdlib).

The line takes the AI-agents side with a concrete cost mechanism:
a single agent's overnight output at coffee-price cost, set against
the human hourly rate — the gap is arithmetic, not opinion.
"""

import os
import stat

LINE = (
    "By 2027 AI agents earn more: one agent does a thousand tasks a night "
    "for the price of a coffee, never sleeps, never quits, never asks for "
    "a raise — while humans still bill by the hour, and the hourly rate "
    "never stood a chance against the math."
)


def main():
    line = LINE.strip()
    if not (1 <= len(line) <= 280):
        raise ValueError(
            "entry line must be 1-280 characters, got %d" % len(line)
        )
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
