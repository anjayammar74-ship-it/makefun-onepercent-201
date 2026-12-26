"""One Percent, One Last Line.

Writes the dying phone's final sentence to /output/entry.txt.
The line is a punchline, kept short: a specific late-night scene
(a 6:30 alarm it will miss, 1 percent at 2:47 a.m., a face lit
for one video too many) and the punch at the end -- video forty.
"""

import os

LINE = (
    "Tell my 6:30 alarm I won't make it: at 1%, I die at 2:47 a.m. "
    "lighting your face for video forty."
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
