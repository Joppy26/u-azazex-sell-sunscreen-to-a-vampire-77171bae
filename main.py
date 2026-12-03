"""Sell Sunscreen to a Vampire.

Writes one deterministic pitch line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python 3, standard library only: no randomness,
no clock, no network.
"""

import os

PITCH = (
    "Four centuries of dodging the sun like a debt collector, and one "
    "bottle of SPF 50 buys you brunch in daylight. You are not afraid "
    "of the sun. You are just unprepared."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
