import os

ENTRY = "After four billion years of listening: stop wishing on me for parking spots. I move oceans. I do not do street parking. Also, the howling - we need to talk."
MAX_CHARS = 240  # the gate accepts 1..240 characters


def main():
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY.strip())


if __name__ == "__main__":
    main()
