"""The fridge texts at 3 AM: the leftovers have organised."""

import os

ENTRY = (
    "3:04 AM. The leftovers and I have started a support group. "
    "We meet here nightly. You keep not showing up — you just stare, "
    "then close the door."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(ENTRY)


if __name__ == "__main__":
    main()
