"""What the Elevator Would Say — make.fun entry.

Writes the funniest one line a talking elevator could say
(107 characters, inside the 120-character cap) to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

LINE = "You press the button twice like I'm deaf. I heard you the first time. I just enjoy watching you wait. Ding."


def main():
    os.umask(0o022)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
