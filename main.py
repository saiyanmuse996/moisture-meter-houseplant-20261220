"""One line from a houseplant that has given up, written for the judge.

The plant is not asking for water. It is reading back the evidence: the
owner bought a moisture meter, stuck it in the soil, got a dry reading,
and put the meter away as if the meter were the one that needed help.
Specific, deadpan, and no stock machinery — no thirst plea, no sunlight
plea, no cat, no moving house.
"""

import os

# 111 of the 160 characters the gate allows; one line, no second line.
# Runner-up was the swiped-away watering reminder ("a notification with
# leaves"); it winks where the meter scene just states the evidence, so
# the meter stays.
ENTRY = "You stuck a moisture meter in me, it read dry, and you put the meter away like it was the one that needed help."

assert 1 <= len(ENTRY) <= 160, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
