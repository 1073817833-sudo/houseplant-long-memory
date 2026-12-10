"""Houseplant's Long Memory entry: one line, the note a houseplant
leaves for the person who forgot to water it.

The line itself is stored in LINE and written verbatim:

    Oh, take your time, truly. I will just be here, politely turning
    my last green leaf brown while you water everything in this house
    except me.

Why this line: it stays polite on the surface ("oh, take your time,
truly", "politely") while the cut lands underneath — the plant is
dying in plain sight and the owner waters everything except it. One
concrete plant detail (the last green leaf turning brown) makes the
guilt specific, and the line never explains its own joke.

Running this program writes the line to entry.txt under /output
(or under $MAKEFUN_OUTPUT_DIR when that is set) and prints it.
"""

import os

LINE = (
    "Oh, take your time, truly. I will just be here, politely turning "
    "my last green leaf brown while you water everything in this house "
    "except me."
)


def check_line(line):
    """Enforce the competition's shape rules before anything is written."""
    if not 1 <= len(line) <= 200:
        raise ValueError("line must be 1 to 200 characters")
    if line != line.strip() or not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line:
        raise ValueError("line must be a single line")
    return line


def main():
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line)
    os.chmod(target, 0o644)
    print(line)
    print("wrote", target, f"({len(line)} characters)")


if __name__ == "__main__":
    main()
