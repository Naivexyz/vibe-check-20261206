"""Entry program for the make.fun Vibe Check bounty.

Writes one line naming the vibe this codebase gives off to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os
import sys

# One sentence, 135 characters: specific (one Python file, three README
# badges), true of this very repo, and fresh — no spaghetti or TODO cliche.
ENTRY_TEXT = (
    "The vibe is a repo with one Python file, one sentence, and three "
    "badges in the README \u2014 a cathedral built around a single line "
    "of text."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    entry_path = os.path.join(out_dir, "entry.txt")

    # The entry text is defined below.
    text = ENTRY_TEXT

    os.makedirs(out_dir, exist_ok=True)
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(text)

    try:
        os.chmod(entry_path, 0o644)
    except OSError:
        pass

    return 0


if __name__ == "__main__":
    sys.exit(main())
