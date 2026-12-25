"""One Percent, One Last Line.

Writes the dying phone's final sentence to /output/entry.txt.
The line is a punchline, kept short: a specific late-night scene
(11:48 p.m., 1 percent, a 4K recording) and one twist at the end --
this is a rescue, not a documentary.
"""

import os

LINE = (
    "It's 11:48 p.m. and I'm at 1% \u2014 stop filming me in 4K and "
    "find a charger; this is a rescue, not a documentary."
)


def main() -> None:
    # Deterministic: same line every run, no clock, no randomness.
    assert 1 <= len(LINE) <= 159, len(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
