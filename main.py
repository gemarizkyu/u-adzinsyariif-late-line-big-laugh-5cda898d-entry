"""One-line excuse for being late to work.

Writes a single original one-line excuse to /output/entry.txt.
Deterministic: no clock, no randomness, no network, no model calls.
The line is 112 characters, one line, inside the 1-140 gate.
"""

from pathlib import Path

MAX_CHARS = 140  # Gate: /output/entry.txt must be 1-140 characters.

SETUP = "My alarm went off at 7,"
TWIST = "but my bed counter-offered ten more minutes"
PUNCH = "and I had to negotiate before I could leave."


def build_excuse() -> str:
    """Assemble the single excuse line from its parts.

    Setup frames it as a real late-for-work excuse; the twist applies
    workplace language (a counter-offer, a negotiation) to the bed, so
    the joke lands in the line itself; the punch arrives on the last
    few words, keeping it short, deadpan and believable enough that a
    boss might actually hear it.
    """
    return f"{SETUP} {TWIST} {PUNCH}"


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = (output_dir / "entry.txt").resolve()
    # Refuse to write outside the intended output directory.
    if output_path.parent != output_dir.resolve():
        raise ValueError("unsafe output path")
    line = build_excuse()
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"excuse line is {len(line)} characters, must be 1-{MAX_CHARS}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("excuse line must be a single line")
    # Write exactly the excuse line: no trailing newline, so the file
    # holds one line of 1-140 characters and nothing else.
    output_path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
