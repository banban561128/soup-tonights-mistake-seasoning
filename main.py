#!/usr/bin/env python3
"""Tonight's Mistake, Tomorrow's Seasoning.

Entry for the make.fun contest "Save the Oversalted Soup".
Running this script writes the entry text to /output/entry.txt.
"""

from pathlib import Path

ENTRY = (
    "For 1,000g oversalted broth, lift out solids. "
    "1) Remove 300g broth; replace with 300g unsalted stock. "
    "2) Stir, heat gently 3 minutes, taste: salt concentration falls about 30%. "
    "3) Still salty? Replace another 200g the same way (about 44% total reduction). "
    "4) Return solids, heat through, add 5g lemon juice if it suits. "
    "5) Freeze removed broth in labeled 25g portions within 2 hours: "
    "tomorrow's seasoning is tonight's mistake. "
    "Principle: equal-weight replacement removes dissolved salt without adding "
    "volume; lemon adjusts flavor, not sodium."
)


MAX_WORDS = 120
MAX_CHARS = 780


def validate(text: str) -> tuple[int, int]:
    """Check the entry against the contest limits and return its size."""
    words = len(text.split())
    chars = len(text)
    if words > MAX_WORDS:
        raise ValueError(f"entry has {words} words, limit is {MAX_WORDS}")
    if chars > MAX_CHARS:
        raise ValueError(f"entry has {chars} characters, limit is {MAX_CHARS}")
    if not text.strip():
        raise ValueError("entry must not be empty")
    return words, chars


def main() -> None:
    words, chars = validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"\n[{words} words, {chars} characters]")


if __name__ == "__main__":
    main()
