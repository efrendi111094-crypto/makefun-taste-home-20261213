#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick.

Writes one home recipe line to /output/entry.txt.
The gate allows 1 to 200 characters of UTF-8 text.
"""

import os


# The dish is Mom's beef rendang. The one trick that makes it taste
# like home is patience at the end: keep it at the lowest simmer
# until the coconut milk splits and the sauce turns dark and glossy.
LINE = (
    "Mom's beef rendang: simmer low till the coconut milk breaks "
    "into dark, glossy oil and the beef sighs apart — then hide "
    "one spoonful, or Dad will 'taste-test' the pot empty."
)


def main() -> None:
    """Write the recipe line, creating the output folder if needed."""
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
