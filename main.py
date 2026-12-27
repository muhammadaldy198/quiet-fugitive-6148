import os

LINE = (
    "I hid you in Marcus's gym bag at 6:30, he carried you to spin class,"
    " and his towel knows your name \u2014 ring there, we're both fugitives."
)


def main():
    # Bounty gate: UTF-8, one line, 1-160 characters.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE.strip() + "\n")


if __name__ == "__main__":
    main()
