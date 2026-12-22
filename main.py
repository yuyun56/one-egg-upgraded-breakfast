"""Write the one-egg breakfast upgrade line.

One smart addition (chilli crisp) does all the work: lacy fried
edges, a molten yolk and the red oil spooned over rice. Plain text,
no URLs or hashtags, under 180 characters.
"""

import os

LINE = (
    "Fry the egg in chilli crisp until the edges lace and shatter, "
    "yolk still molten; spoon the red oil over rice and eat it like "
    "a pocket sunset."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
