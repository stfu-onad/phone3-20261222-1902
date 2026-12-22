"""Your Phone at 3%: one funny sentence from a dying phone."""

import os

LINE = (
    "I had exactly one call left in me at 3%, and you spent it asking "
    "Siri if 3% was enough for exactly one call."
)

assert 1 <= len(LINE) <= 140, len(LINE)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
