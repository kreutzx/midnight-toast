"""Entry for The Midnight Toast Recipe Contest.

Technique first (the measured recipe-board bar): miso butter
caramelised in the pan until toffee-deep. One slice, four pantry
ingredients, exact quantities, times and a doneness smell.
595 characters, inside the 600-char gate.
"""

import os

ENTRY_TEXT = (
    "MISO-BUTTER CARAMEL TOAST — the technique is caramelising miso butter in the pan until it turns toffee-deep. "
    "One thick slice of white bread; pantry four: salted butter, white miso, honey, chilli flakes. "
    "Mash 1 tbsp butter with 1 tsp miso and spread it edge to edge on both sides of the bread. "
    "Fry in a dry pan over medium heat, 2 minutes per side, until deep amber and crisp at the edges; it should smell like toasted marshmallow. "
    "Rest 30 seconds, drizzle 1 tsp honey so it pools in the crumb, and finish with a pinch of chilli flakes. "
    "Salty, caramelised, crunchy-chewy — café toast at midnight."
)


def write_entry() -> str:
    """Write ENTRY_TEXT to the output dir; return the path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return out_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
