"""Emit the final one-percent alarm line as a plain text artifact.

The program has a deliberately narrow job: place one exact sentence in
``entry.txt`` inside the directory named by ``MAKEFUN_OUTPUT_DIR``.  When
that environment variable is absent, the conventional ``/output`` folder
is used instead.
"""

import os
from pathlib import Path


# The sentence below is the submission itself, so its punctuation and
# spacing must survive every run unchanged.
FINAL_LINE = (
    "Tell my 6:30 alarm I won't make it: at 1%, I die at 2:47 a.m. "
    "lighting your face for video forty."
)

# Keep the accepted size explicit: a nonempty line, never longer than the
# competition ceiling of one hundred fifty-nine characters.
MINIMUM_LENGTH = 1
MAXIMUM_LENGTH = 159


def chosen_output_folder() -> Path:
    """Return the configured destination, falling back to ``/output``."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(configured) if configured else Path("/output")


def checked_line(candidate: str) -> str:
    """Validate the line length before anything reaches disk."""
    size = len(candidate)
    if size < MINIMUM_LENGTH:
        raise ValueError("the final line must not be empty")
    if size > MAXIMUM_LENGTH:
        raise ValueError("the final line exceeds 159 characters")
    if candidate != candidate.strip() or "\n" in candidate or "\r" in candidate:
        raise ValueError("the final line must stay on one unpadded line")
    return candidate


def publish_entry() -> Path:
    """Write ``entry.txt`` and return where it landed."""
    destination_folder = chosen_output_folder()
    destination_folder.mkdir(parents=True, exist_ok=True)

    entry_path = destination_folder / "entry.txt"
    entry_path.write_text(checked_line(FINAL_LINE), encoding="utf-8")

    # Graders may run under a different account, so keep the artifact
    # readable by everyone while leaving it writable only by its owner.
    entry_path.chmod(0o644)
    return entry_path


if __name__ == "__main__":
    publish_entry()
