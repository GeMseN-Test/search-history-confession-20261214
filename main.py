"""Search-history confession entry.

The program writes exactly one line to /output/entry.txt: a first-person
confession spoken by someone's search history, carrying concrete search
times and saving its sharpest turn for the final words.
"""

import os

ENTRY = (
    "I hold his 7:02 search, 'can a parrot learn names?', "
    "and his 7:11 panic, 'can a parrot unlearn names?' "
    "His wife gets home at 7:15."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
