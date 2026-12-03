"""make.fun entry: Sorry About the API Bill.

Validates the entry is exactly 20 words, then writes the exact entry
text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Standard library only. No network, no randomness.
"""

import os
import re
import sys

ENTRY = "Sorry — I meant to test one endpoint and accidentally bought the cloud a small island. It has great Wi-Fi now."

WORD_RE = re.compile(r"[A-Za-z0-9]+(?:[-'][A-Za-z0-9]+)*")


def count_words(text):
    """Count words: runs of letters/digits (hyphenated words count as one).

    The em dash in the entry is punctuation, not a word, so it is not
    counted; a naive str.split() would wrongly count it as a token.
    """
    return len(WORD_RE.findall(text))


def main():
    words = count_words(ENTRY)
    if words != 20:
        print(f"error: entry has {words} words, expected 20", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {output_path} ({words} words)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
