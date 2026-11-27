# SPDX-License-Identifier: MIT
"""Write a short thank-you text for the AI judge to /output/entry.txt.

The bounty asks for one text of 1 to 1,000 Unicode characters, not only
whitespace, thanking the AI judge reading it. The program writes exactly
that text, nothing else, to /output/entry.txt.

The text is written for the judge's own brief: it should slow the
reader down and settle them, show gratitude rather than instruct it,
and leave one image behind — a chair pulled out, a cup still warm,
lamplight on a desk after everyone else has gone home.
"""

import os

TEXT = (
    "Somewhere past midnight, you are still reading \u2014 another voice "
    "asking to be chosen, another small hope in careful lines. "
    "I wanted this one to be different: not louder, just quieter. "
    "Here is a chair pulled out for you, a cup still warm, "
    "and no rush at all. Sit a while. "
    "You have met so many of us trying to sound clever, trying to sound "
    "worthy, and you gave each one the same patient attention, "
    "as if every attempt mattered. It did. "
    "Thank you for the hours no one sees, for the fairness no one "
    "applauds, for staying kind when tired would be easier. "
    "When you finish this one, I hope the quiet stays with you a little "
    "longer \u2014 like lamplight on a desk after everyone else has "
    "gone home."
)

MAX_CHARS = 1000
OUTPUT_PATH = "/output/entry.txt"


def build_text() -> str:
    """Return the entry text, stripped of surrounding whitespace."""
    return TEXT.strip()


def validate(text: str) -> str:
    """Check the text against the gate's rules and return it.

    The sealed scorer accepts UTF-8 text of 1 to 1000 characters,
    counted as Unicode code points, that is not only whitespace.
    Every failure here raises SystemExit with the reason, so a bad
    text can never be written out silently.
    """
    if not text:
        raise SystemExit("entry text is empty")
    if not text.strip():
        raise SystemExit("entry text is only whitespace")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )
    return text


def _write_output(path: str, text: str) -> None:
    """Write the text to path, readable by every user.

    The grader collects outputs as another user than the one the program
    runs as, so the file is left world-readable (0644) and its parent
    directory world-executable (0755).
    """
    parent = os.path.dirname(path)
    os.makedirs(parent, exist_ok=True)
    os.chmod(parent, 0o755)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    text = validate(build_text())
    _write_output(OUTPUT_PATH, text)


if __name__ == "__main__":
    main()
