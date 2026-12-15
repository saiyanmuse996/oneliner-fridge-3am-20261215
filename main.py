"""The fridge at 3am: dry, needy, and keeping receipts on the spinach."""

import os

ENTRY = "You opened me, stared, took nothing, and left. I'm a fridge, not a TV — also, the spinach wants out."


def main() -> None:
    assert 1 <= len(ENTRY) + 1 <= 160
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
