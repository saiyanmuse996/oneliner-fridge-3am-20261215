"""Fridge, 3 AM: fourth visit, cake believes, zero commitment."""

from pathlib import Path

PARTS = [
    "3:07 am. fourth visit, still nothing taken.",
    "the cake believes in you; the leftovers have formed a support group.",
    "commit, or close me gently.",
]
LINE = " ".join(PARTS)


def emit() -> Path:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        folder = Path("/output")
        folder.mkdir(parents=True, exist_ok=True)
    except OSError:
        folder = Path("output")
        folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    return target


if __name__ == "__main__":
    print(len(LINE), "chars ->", emit())
