#!/usr/bin/env python3
"""Build the EMC for Alex's Mobs icon candidates from the host avatar + philosopher's stone.

Nothing in branding/ is shipped directly except the 64x64 resized logo copied
into forge-1.20.1/src/alexs_mobs_emc.png.

    python3 branding/make_candidates.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

BRANDING = Path(__file__).resolve().parent
MOD = BRANDING.parent
DEV = MOD.parent
HOST = BRANDING / "_src" / "host_avatar.png"
STONE = DEV / "mod-073-undergarden-emc" / "branding" / "_assets" / "philosophers_stone_16.png"
LOGO_64 = MOD / "forge-1.20.1" / "src" / "alexs_mobs_emc.png"
SIZE = 512

GOLD = (232, 163, 61, 255)
GOLD_DARK = (150, 92, 24, 255)
NAVY = (26, 30, 52, 255)


def base() -> Image.Image:
    im = Image.open(HOST).convert("RGBA")
    return im.resize((SIZE, SIZE), Image.Resampling.LANCZOS)


def ring(draw: ImageDraw.ImageDraw, inset: int, width: int, outer: tuple, inner: tuple | None = None, radius: int = 8) -> None:
    box = [inset, inset, SIZE - 1 - inset, SIZE - 1 - inset]
    draw.rounded_rectangle(box, radius=radius, outline=outer, width=width)
    if inner is not None:
        box2 = [inset + width, inset + width, SIZE - 1 - inset - width, SIZE - 1 - inset - width]
        draw.rounded_rectangle(box2, radius=max(2, radius - 2), outline=inner, width=2)


def stone_overlay(im: Image.Image, factor: int, pos: tuple[int, int] | None = None) -> None:
    s = Image.open(STONE).convert("RGBA")
    s = s.resize((s.width * factor, s.height * factor), Image.Resampling.NEAREST)
    if pos is None:
        pos = ((SIZE - s.width) // 2, (SIZE - s.height) // 2)
    im.alpha_composite(s, pos)


def candidate(factor: int, frame: str, pos: tuple[int, int] | None = None) -> Image.Image:
    im = base()
    stone_overlay(im, factor, pos)
    d = ImageDraw.Draw(im)
    if frame == "calm":
        ring(d, 10, 8, GOLD, GOLD_DARK)
    elif frame == "thick":
        ring(d, 6, 16, GOLD_DARK)
        ring(d, 26, 8, GOLD, GOLD_DARK)
    elif frame == "edge":
        ring(d, 2, 5, NAVY)
    return im


def main() -> None:
    cands = [
        ("A", candidate(18, "calm", ((SIZE - 16 * 18) // 2, 136))),  # 288px below title, calm ring
        ("B", candidate(20, "calm")),                               # 320px centered, calm ring
        ("C", candidate(16, "thick", ((SIZE - 16 * 16) // 2, 152))), # 256px below title, heavy ring
        ("D", candidate(14, "edge", (SIZE - 16 * 14 - 20, SIZE - 16 * 14 - 20))),  # 224px bottom-right, edge
    ]

    for name, im in cands:
        p = BRANDING / f"alexs_mobs_emc_icon_{name}_512.png"
        im.save(p)
        print("wrote", p.relative_to(MOD), im.size)

    sheet = Image.new("RGBA", (SIZE * 2 + 24, SIZE * 2 + 24 + 28), (24, 24, 28, 255))
    dd = ImageDraw.Draw(sheet)
    for i, (name, im) in enumerate(cands):
        x = 8 + (i % 2) * (SIZE + 8)
        y = 28 + (i // 2) * (SIZE + 8)
        sheet.alpha_composite(im, (x, y))
        dd.text((x + 6, y - 20), f"Candidate {name}", fill=(255, 255, 255, 255))
    sheet_p = BRANDING / "alexs_mobs_emc_icon_sheet.png"
    sheet.save(sheet_p)
    print("wrote", sheet_p.relative_to(MOD), sheet.size)

    # Default adoption: Candidate A
    adopted = cands[0][1]
    adopted.save(BRANDING / "alexs_mobs_emc.png")
    adopted.resize((64, 64), Image.Resampling.LANCZOS).save(LOGO_64)
    print("wrote branding/alexs_mobs_emc.png (512x512) and forge-1.20.1/src/alexs_mobs_emc.png (64x64)")


if __name__ == "__main__":
    main()
