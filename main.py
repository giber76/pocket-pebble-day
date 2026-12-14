"""Writes one tiny invented holiday to /output/entry.txt.

Pocket Pebble Day turns a pebble in your pocket into a small ritual:
every time your thumb finds it, you silently wish a stranger well.
The name is crisp and alliterative, the celebration costs nothing,
needs no props beyond a pebble, and can start the moment you read it.
"""

import os

HOLIDAY = (
    "Pocket Pebble Day: carry a smooth pebble; each time your thumb "
    "finds it, silently wish the nearest stranger one tiny good thing."
)


def main() -> None:
    assert 1 <= len(HOLIDAY) <= 140
    assert "\n" not in HOLIDAY
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(HOLIDAY + "\n")
    print(HOLIDAY)


if __name__ == "__main__":
    main()
