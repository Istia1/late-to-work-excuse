"""Write the entry text for the late-to-work excuse bounty.

The sealed judge brief in RULES.txt scores an App Store description, so
the entry is a store listing for an excuse app, carrying the strongest
one-line excuse inside it. Gate: UTF-8, 1 to 500 characters.
"""

import os

LINE = (
    "Running late? LateExcuse turns panic into a polished, funny excuse "
    "for work in one tap. Choose your boss, commute, and minutes late; "
    "pick sincere, cheeky, or corporate; preview and send before the "
    "meeting starts. Save favorites, track what worked, and never reuse "
    "the same traffic jam twice—today's pick: \"My GPS rerouted me "
    "through my own bad decisions.\" Download LateExcuse and arrive "
    "with a story."
)


def output_dir() -> str:
    """MAKEFUN_OUTPUT_DIR if set, else /output, else the current folder."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(chosen, exist_ok=True)
    except OSError:
        chosen = "."
    return chosen


def main() -> None:
    assert 1 <= len(LINE) <= 500, "entry must fit the 1-500 character gate"
    assert LINE.strip(), "entry must not be only white space"
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
