#!/usr/bin/env python3
"""Write one genius instant-noodle upgrade to /output/entry.txt.

One line, one upgrade: a cracked egg swirled into the simmering broth.
"""

# One egg, zero extra fuss — the cheapest shortcut from a packet to a proper ramen bowl.
import os

ENTRY = (
    "Crack an egg into the simmering broth and swirl it into silky golden "
    "ribbons \u2014 the rich, velvety strands turn your instant noodles into "
    "a ramen-shop bowl."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
