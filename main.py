"""What the Elevator Would Say — make.fun entry.

Writes the funniest one line a talking elevator could say
(107 characters, inside the 120-character cap) to /output/entry.txt.
Deterministic: the same line on every run.
"""

import os

LINE = "You press the button twice like I'm deaf. I heard you the first time. I just enjoy watching you wait. Ding."


def main():
    os.umask(0o022)
    # Guard the gate before writing: the sealed scorer only judges
    # entry.txt when it holds 1 to 120 characters of non-blank text.
    line = LINE.strip()
    if not 1 <= len(line) <= 120:
        raise ValueError(f"entry line is {len(line)} characters, must be 1-120")
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
