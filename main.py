"""Three-ingredient home recipe that tastes expensive.

Writes one recipe line to /output/entry.txt.
Ingredients: eggs, sourdough, aged Parmesan.
Trick: foaming brown butter.
"""
from pathlib import Path

# Chosen line (156 chars): the hot pan makes the sourdough
# drag vivid and cookable; the $30 bistro plate is the payoff.
LINE = (
    "Crack two eggs into foaming brown butter, drag torn sourdough "
    "through the hot pan, snow it with aged Parmesan — breakfast "
    "that eats like a $30 bistro plate."
)

if __name__ == "__main__":
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")
