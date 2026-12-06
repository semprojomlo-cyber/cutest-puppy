"""Draw the Cutest Puppy entry for make.fun.

Running this program draws one cute puppy portrait with PIL and
saves it to /output/entry.png. No network, no extra files.

All geometry is written in final-image coordinates (960x960) and a
thin wrapper scales every primitive by S, so the picture is drawn
supersampled and downscaled for smooth edges.
"""

import os

from PIL import Image, ImageDraw

S = 2  # supersampling factor
SIZE = 960


class SD:
    """ImageDraw wrapper that scales coordinates by S."""

    def __init__(self, img):
        self.d = ImageDraw.Draw(img, "RGBA")

    def ellipse(self, box, fill):
        self.d.ellipse([v * S for v in box], fill=fill)

    def polygon(self, pts, fill):
        self.d.polygon([(x * S, y * S) for x, y in pts], fill=fill)

    def rectangle(self, box, fill):
        self.d.rectangle([v * S for v in box], fill=fill)

    def line(self, pts, fill, width=1):
        self.d.line([(x * S, y * S) for x, y in pts], fill=fill, width=width * S)

    def arc(self, box, a0, a1, fill, width=1):
        self.d.arc([v * S for v in box], a0, a1, fill=fill, width=width * S)

    def pieslice(self, box, a0, a1, fill):
        self.d.pieslice([v * S for v in box], a0, a1, fill=fill)


def draw_puppy():
    img = Image.new("RGB", (SIZE * S, SIZE * S), (168, 216, 234))
    raw = ImageDraw.Draw(img)
    d = SD(img)

    # Soft backdrop: sky gradient, sun glow, grass band at the bottom.
    for y in range(SIZE * S):
        t = y / (SIZE * S)
        top, bot = (168, 216, 234), (250, 240, 205)
        col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        raw.line([(0, y), (SIZE * S, y)], fill=col)
    d.ellipse((700, 40, 900, 240), (255, 236, 170))
    d.ellipse((715, 55, 885, 225), (255, 244, 190))
    d.rectangle((0, 800, SIZE, SIZE), (140, 205, 130))
    d.rectangle((0, 830, SIZE, SIZE), (122, 192, 112))

    cx, cy = 480, 500  # puppy centre

    # Tail, wagging up behind the body: a thick rounded stroke.
    d.line([(cx + 215, cy + 300), (cx + 300, cy + 190), (cx + 330, cy + 95)], (176, 124, 74), width=40)
    d.ellipse((cx + 312, cy + 72, cx + 352, cy + 112), (176, 124, 74))
    d.ellipse((cx + 196, cy + 282, cx + 236, cy + 322), (232, 183, 124))
    # Body with a lighter belly.
    d.ellipse((cx - 250, cy + 90, cx + 250, cy + 430), (232, 183, 124))
    d.ellipse((cx - 150, cy + 150, cx + 150, cy + 430), (250, 226, 188))
    # Front paws, oversized on purpose — puppies have not grown into them.
    d.ellipse((cx - 235, cy + 320, cx - 60, cy + 435), (250, 226, 188))
    d.ellipse((cx + 60, cy + 320, cx + 235, cy + 435), (250, 226, 188))
    for px in (cx - 148, cx + 148):
        for toe in (-38, 0, 38):
            d.ellipse((px + toe - 17, cy + 345, px + toe + 17, cy + 385), (240, 170, 150))

    # Floppy ears, darker than the coat, framing the face.
    d.ellipse((cx - 300, cy - 300, cx - 105, cy + 60), (150, 98, 58))
    d.ellipse((cx + 105, cy - 300, cx + 300, cy + 60), (150, 98, 58))
    d.ellipse((cx - 268, cy - 268, cx - 132, cy + 20), (176, 124, 74))
    d.ellipse((cx + 132, cy - 268, cx + 268, cy + 20), (176, 124, 74))

    # Head and muzzle.
    d.ellipse((cx - 215, cy - 290, cx + 215, cy + 130), (240, 198, 138))
    d.ellipse((cx - 118, cy - 30, cx + 118, cy + 125), (253, 234, 205))
    # Nose, smile and a happily lolling tongue.
    d.ellipse((cx - 42, cy + 2, cx + 42, cy + 52), (70, 45, 40))
    d.ellipse((cx - 16, cy + 8, cx + 4, cy + 24), (130, 100, 90))
    d.arc((cx - 62, cy + 30, cx, cy + 92), 15, 160, (90, 55, 45), width=5)
    d.arc((cx, cy + 30, cx + 62, cy + 92), 20, 165, (90, 55, 45), width=5)
    d.pieslice((cx - 34, cy + 62, cx + 34, cy + 152), 0, 180, (244, 140, 160))
    d.line([(cx, cy + 78), (cx, cy + 128)], (214, 100, 125), width=4)

    # Big round eyes with double highlights — the cuteness core.
    for ex in (cx - 108, cx + 108):
        d.ellipse((ex - 40, cy - 168, ex + 40, cy - 82), (46, 30, 24))
        d.ellipse((ex - 15, cy - 156, ex + 9, cy - 130), (255, 255, 255))
        d.ellipse((ex + 6, cy - 116, ex + 20, cy - 102), (255, 255, 255))
    # Rosy cheeks and eyebrow dots.
    d.ellipse((cx - 196, cy - 66, cx - 106, cy - 6), (248, 168, 158))
    d.ellipse((cx + 106, cy - 66, cx + 196, cy - 6), (248, 168, 158))
    d.ellipse((cx - 128, cy - 208, cx - 88, cy - 186), (150, 98, 58))
    d.ellipse((cx + 88, cy - 208, cx + 128, cy - 186), (150, 98, 58))

    # Collar with a golden heart tag.
    d.rectangle((cx - 150, cy + 132, cx + 150, cy + 164), (224, 84, 96))
    hx, hy = cx, cy + 180
    d.polygon([(hx, hy + 26), (hx - 26, hy), (hx - 13, hy - 16), (hx, hy - 4),
               (hx + 13, hy - 16), (hx + 26, hy)], (255, 196, 64))

    # Floating hearts and sparkles drifting around the puppy.
    def heart(x, y, s, col):
        # Two round lobes over a downward triangle reads as a heart.
        d.ellipse((x - s, y - s, x, y), col)
        d.ellipse((x, y - s, x + s, y), col)
        d.polygon([(x - s + 2, y - s // 3), (x + s - 2, y - s // 3), (x, y + s)], col)
    heart(120, 210, 26, (244, 120, 150))
    heart(838, 300, 21, (244, 120, 150))
    heart(862, 648, 17, (255, 170, 190))
    for sx, sy in ((150, 420), (820, 520), (90, 640)):
        d.polygon([(sx, sy - 16), (sx + 4, sy - 4), (sx + 16, sy), (sx + 4, sy + 4),
                   (sx, sy + 16), (sx - 4, sy + 4), (sx - 16, sy), (sx - 4, sy - 4)],
                  (255, 255, 255))
    return img


def main() -> None:
    img = draw_puppy()
    img = img.resize((SIZE, SIZE), Image.LANCZOS)
    os.makedirs("/output", exist_ok=True)
    img.save("/output/entry.png")


if __name__ == "__main__":
    main()
