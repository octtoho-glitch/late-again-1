#!/usr/bin/env python3
"""A program that writes one line: the funniest single excuse for arriving late."""
# Late-excuse recipe: the excuse IS the lateness - he arrived at 8:40 and spent twenty minutes rehearsing the excuse instead of walking in - one sentence, one concrete scene, spoken rhythm, no stock traffic or alarm gag.
# The brief docks stock traffic/alarm/bus lines, so the lateness is self-inflicted and specific - twenty minutes rehearsing in the car park - and the excuse never blames the road.
import os

TEXT = "I'm late because I arrived at 8:40 and spent twenty minutes in the car park rehearsing a good excuse instead of walking in."
MAX_CHARS = 140  # the gate: /output/entry.txt must be 1-140 chars


def main():
    assert 1 <= len(TEXT) <= MAX_CHARS, "entry text outside the gate"
    # The grader reads /output/entry.txt; locally fall back to ./output/entry.txt.
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
