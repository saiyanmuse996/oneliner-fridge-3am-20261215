"""Fridge, 3 AM: cake, if this is about courage."""

from pathlib import Path

LINE = ("hi. it's me. you opened me twice, took nothing, and sighed. "
        "the cake from sunday is still here if this is about courage.")
assert 0 < len(LINE) <= 160, len(LINE)


def emit() -> Path:
    folder = Path("/output")
    try:
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(f"{len(LINE)} chars ->", emit())
