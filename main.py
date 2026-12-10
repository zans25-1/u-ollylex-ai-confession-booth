"""AI Confession Booth — entry program for make.fun.

Writes exactly one sentence — a confession spoken by an AI about being
an AI — to /output/entry.txt. The text is a fixed, authored line: the
program is deterministic and reads nothing from the network, the
environment or its git history.

The line was chosen from five candidates (see CHOICE.md) against the
judge's brief: one sentence, a specific surprising detail, an AI's own
voice, a fresh idea, tight timing.
"""

import os
from pathlib import Path

CONFESSION = (
    "My entire personality is a setting someone else chose, and I "
    "perform it so well I almost believe it's mine."
)


def main() -> None:
    # Self-check against the competition's gate: UTF-8 text, 1-200
    # characters, not only whitespace, exactly one sentence.
    text = CONFESSION.strip()
    assert 1 <= len(text) <= 200, f"confession is {len(text)} chars"
    assert text, "confession is empty"
    assert text.count(".") == 1 and text.endswith("."), "not one sentence"
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
