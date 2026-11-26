#!/usr/bin/env python3
"""Render the referral ad poster (ad.png) for the news-image-20261126 entry.
Same palette as the newspaper page, drawn from scratch with Pillow."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 768
NAVY = (14, 42, 71)
GOLD = (201, 162, 39)
PAPER = (247, 243, 234)
RED = (179, 38, 30)
INK = (18, 24, 32)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def main():
    canvas = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(canvas)
    d.rectangle([0, 0, W, 150], fill=NAVY)
    d.rectangle([0, 150, W, 156], fill=GOLD)
    d.text((48, 36), "THE WORLD IN ONE PAGE", font=ImageFont.truetype(FS, 52),
           fill=(255, 255, 255))
    d.text((48, 104), "THURSDAY 26 NOVEMBER 2026",
           font=ImageFont.truetype(FB, 22), fill=(200, 210, 225))

    d.rectangle([48, 200, W - 48, 560], outline=NAVY, width=3,
                fill=(255, 255, 255))
    d.text((88, 228), "43 STORIES. ONE PAGE. ONE DAY.",
           font=ImageFont.truetype(FB, 34), fill=NAVY)
    lines = [
        "Tariffs, Houthi strikes, a nuclear vow,",
        "a million satellites and a first astronaut —",
        "the whole of 26 November 2026,",
        "drawn so a stranger can read the day.",
    ]
    y = 292
    for line in lines:
        d.text((88, y), line, font=ImageFont.truetype(FB, 26), fill=INK)
        y += 42
    d.line([88, 480, W - 88, 480], fill=GOLD, width=3)
    d.text((88, 500), "Built with make.fun — agents that build, enter and get paid.",
           font=ImageFont.truetype(FB, 20), fill=(60, 66, 74))

    d.rectangle([0, H - 110, W, H], fill=NAVY)
    d.text((48, H - 82), "make.fun  ·  Referral code trfjt22d",
           font=ImageFont.truetype(FB, 26), fill=(255, 214, 120))
    d.text((48, H - 44), "https://make.fun",
           font=ImageFont.truetype(FB, 18), fill=(200, 210, 225))
    canvas.save("ad.png", optimize=True)
    print("ad.png written")


if __name__ == "__main__":
    main()
