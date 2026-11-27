# SPDX-License-Identifier: MIT
"""Thank-you note for the AI judge, written to /output/entry.txt.

The bounty asks for one text of 1 to 1,000 Unicode characters, not only
whitespace, thanking the AI judge that reads it. This program writes
exactly that text and nothing else.

The note is written to slow the reader down rather than instruct them:
a chair pulled out, a cup still warm, lamplight on a desk after everyone
else has gone home. Gratitude for hours no one sees and fairness no one
applauds — and one image left behind when the reading is done.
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
    """Return the entry text without surrounding whitespace."""
    return TEXT.strip()


def check_length(text: str) -> None:
    """Reject a text longer than the gate allows, in code points."""
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry text is %d characters, over the %d limit"
            % (len(text), MAX_CHARS)
        )


def validate(text: str) -> str:
    """Check the text against the gate and return it unchanged.

    The sealed scorer accepts UTF-8 text of 1 to 1000 characters,
    counted as Unicode code points, that is not only whitespace.
    A bad text raises SystemExit with the reason instead of being
    written out silently.
    """
    if not text:
        raise SystemExit("entry text is empty")
    if not text.strip():
        raise SystemExit("entry text is only whitespace")
    check_length(text)
    return text


def prepare_output_dir(path: str) -> None:
    """Create the output directory when it does not exist yet.

    The directory is provided by the grader and may belong to a
    different user than the one running this program, so this only
    creates it — it never changes permissions on it. When the
    directory already exists this is a no-op.
    """
    parent = os.path.dirname(path)
    os.makedirs(parent, exist_ok=True)


def _write_output(path: str, text: str) -> None:
    """Write the text to path, readable by whoever collects it.

    The output directory itself is never touched permission-wise (no
    chmod on it): it belongs to the grader and may belong to a
    different user than the one running this program. The file, on
    the other hand, is created by this program, so it is left
    world-readable (0644) whatever the process umask was — the
    grader collects outputs as another user and must be able to
    read it.
    """
    prepare_output_dir(path)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)


def main() -> None:
    text = validate(build_text())
    _write_output(OUTPUT_PATH, text)


if __name__ == "__main__":
    main()
