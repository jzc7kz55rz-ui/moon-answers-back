"""The Moon finally answers back: one line, written to /output/entry.txt.

Four billion years of listening, one line of feedback.
"""

import sys

MOON_SAYS = "After four billion years of listening: stop wishing on me for parking spots. I move oceans. I do not do street parking. Also, the howling - we need to talk."
MAX_CHARS = 240


def entry_text():
    text = MOON_SAYS.strip()
    assert 1 <= len(text) <= MAX_CHARS, "entry must fit the gate"
    return text


def main():
    text = entry_text()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as out:
            out.write(text)
    except OSError:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
