"""Product Photo Prompt Formula entry.

Writes one reusable fill-in prompt formula plus one filled example
to /output/entry.txt (UTF-8, 1-780 chars, under 120 words).
"""

import os

ENTRY = (
    "FORMULA (swap [PRODUCT]+[ACCENT] only): Studio photo, "
    "[PRODUCT: material/size] centred on [BACKGROUND: seamless #F7F3EC "
    "sweep]; [ANGLE: eye-level 15° three-quarter]; [LENS: 85mm, f/8, "
    "deep focus]; [LIGHT: 5500K softbox 45° upper-left (10:30), bounce "
    "card right, soft shadow]; [STYLE: photoreal catalogue, true colour, "
    "legible label, 4K]; one [ACCENT] lower-left, blurred; 1:1, 75% "
    "frame-fill. No hands/text/glare/clutter.\n"
    "EXAMPLE: 30ml amber-glass serum dropper bottle, black ribbed cap, "
    "centred on seamless #F7F3EC sweep; eye-level 15° three-quarter; "
    "85mm, f/8, deep focus; 5500K softbox 45° upper-left, bounce card "
    "right, soft shadow; photoreal catalogue, true colour, legible "
    "label, 4K; eucalyptus sprig lower-left, blurred; 1:1, 75% "
    "frame-fill. No hands/text/glare/clutter."
)


def main() -> None:
    text = ENTRY
    assert 1 <= len(text) <= 780, len(text)
    assert len(text.split()) < 120, len(text.split())
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
