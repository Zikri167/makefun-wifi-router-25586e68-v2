#!/usr/bin/env python3
"""One-line confession from a Wi-Fi router."""

import os

ENTRY = (
    "I don't die nightly; I kick your TV off right at the finale because "
    "its DHCP lease on my affection expired in 2019 and nobody renewed it."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
