"""Fridge, 3 AM: four visits, zero commitment."""

import os

LINE = ("3:07 am. fourth visit, still nothing taken. the cake believes in you; "
        "the leftovers have formed a support group. commit or close me gently.")

def main():
    assert 0 < len(LINE) <= 160, len(LINE)
    folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(len(LINE), LINE)

if __name__ == "__main__":
    main()
