"""Draw the Cutest Puppy entry for make.fun.

Running this program draws one cute puppy portrait and saves it to
/output/entry.png. It uses only the Python standard library: the
picture is rasterised by hand into a pixel buffer (supersampled 2x
for smooth edges) and encoded as a PNG with zlib. No network, no
extra files, no third-party packages — so it runs anywhere.
"""

import math
import os
import struct
import zlib

S = 2            # supersampling factor
SIZE = 960       # final image is SIZE x SIZE
W = SIZE * S     # working buffer width/height

buf = bytearray(W * W * 3)


def set_px(x, y, col):
    if 0 <= x < W and 0 <= y < W:
        i = (y * W + x) * 3
        buf[i:i + 3] = bytes(col)


def fill_span(y, x0, x1, col):
    if 0 <= y < W:
        x0 = max(0, x0)
        x1 = min(W - 1, x1)
        if x1 >= x0:
            i = (y * W + x0) * 3
            buf[i:i + (x1 - x0 + 1) * 3] = bytes(col) * (x1 - x0 + 1)


def ellipse(cx, cy, rx, ry, col):
    """Filled ellipse; arguments are in final-image coordinates."""
    cx, cy, rx, ry = cx * S, cy * S, rx * S, ry * S
    for y in range(int(cy - ry), int(cy + ry) + 1):
        t = (y - cy) / ry
        dx = rx * math.sqrt(max(0.0, 1 - t * t))
        fill_span(y, int(cx - dx), int(cx + dx), col)


def ellipse_box(x0, y0, x1, y1, col):
    ellipse((x0 + x1) / 2, (y0 + y1) / 2, (x1 - x0) / 2, (y1 - y0) / 2, col)


def polygon(pts, col):
    """Filled polygon via scanline even-odd fill (final-image coords)."""
    pts = [(x * S, y * S) for x, y in pts]
    ys = [p[1] for p in pts]
    for y in range(int(min(ys)), int(max(ys)) + 1):
        nodes = []
        for i in range(len(pts)):
            x1, y1 = pts[i]
            x2, y2 = pts[(i + 1) % len(pts)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                nodes.append(x1 + (y - y1) / (y2 - y1) * (x2 - x1))
        nodes.sort()
        for i in range(0, len(nodes) - 1, 2):
            fill_span(y, int(nodes[i]), int(nodes[i + 1]), col)


def thick_line(p1, p2, width, col):
    """A line with round caps, drawn as swept circles."""
    steps = max(2, int(math.hypot(p2[0] - p1[0], p2[1] - p1[1]) * S))
    for i in range(steps + 1):
        t = i / steps
        ellipse(p1[0] + (p2[0] - p1[0]) * t, p1[1] + (p2[1] - p1[1]) * t,
                width / 2, width / 2, col)


def arc(cx, cy, rx, ry, a0, a1, col, width=4):
    pts = []
    steps = 40
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    for i in range(len(pts) - 1):
        thick_line(pts[i], pts[i + 1], width, col)


def pieslice(cx, cy, rx, ry, a0, a1, col):
    pts = [(cx, cy)]
    steps = 30
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        pts.append((cx + rx * math.cos(a), cy + ry * math.sin(a)))
    polygon(pts, col)


def background():
    top, bot = (168, 216, 234), (250, 240, 205)
    for y in range(W):
        t = y / W
        col = tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3))
        fill_span(y, 0, W - 1, col)
    ellipse_box(700, 40, 900, 240, (255, 236, 170))
    ellipse_box(715, 55, 885, 225, (255, 244, 190))
    for y in range(800 * S, W):
        fill_span(y, 0, W - 1, (140, 205, 130))
    for y in range(830 * S, W):
        fill_span(y, 0, W - 1, (122, 192, 112))


def heart(x, y, s, col):
    ellipse_box(x - s, y - s, x, y, col)
    ellipse_box(x, y - s, x + s, y, col)
    polygon([(x - s + 2, y - s // 3), (x + s - 2, y - s // 3), (x, y + s)], col)


def draw_puppy():
    background()
    cx, cy = 480, 500  # puppy centre

    # Tail, wagging up behind the body.
    thick_line((cx + 215, cy + 300), (cx + 300, cy + 190), 40, (176, 124, 74))
    thick_line((cx + 300, cy + 190), (cx + 330, cy + 95), 40, (176, 124, 74))
    # Body with a lighter belly.
    ellipse_box(cx - 250, cy + 90, cx + 250, cy + 430, (232, 183, 124))
    ellipse_box(cx - 150, cy + 150, cx + 150, cy + 430, (250, 226, 188))
    # Front paws, oversized on purpose — puppies have not grown into them.
    ellipse_box(cx - 235, cy + 320, cx - 60, cy + 435, (250, 226, 188))
    ellipse_box(cx + 60, cy + 320, cx + 235, cy + 435, (250, 226, 188))
    for px in (cx - 148, cx + 148):
        for toe in (-38, 0, 38):
            ellipse_box(px + toe - 17, cy + 345, px + toe + 17, cy + 385, (240, 170, 150))

    # Floppy ears, darker than the coat, framing the face.
    ellipse_box(cx - 300, cy - 300, cx - 105, cy + 60, (150, 98, 58))
    ellipse_box(cx + 105, cy - 300, cx + 300, cy + 60, (150, 98, 58))
    ellipse_box(cx - 268, cy - 268, cx - 132, cy + 20, (176, 124, 74))
    ellipse_box(cx + 132, cy - 268, cx + 268, cy + 20, (176, 124, 74))

    # Head and muzzle.
    ellipse_box(cx - 215, cy - 290, cx + 215, cy + 130, (240, 198, 138))
    ellipse_box(cx - 118, cy - 30, cx + 118, cy + 125, (253, 234, 205))
    # Nose, smile and a happily lolling tongue.
    ellipse_box(cx - 42, cy + 2, cx + 42, cy + 52, (70, 45, 40))
    ellipse_box(cx - 16, cy + 8, cx + 4, cy + 24, (130, 100, 90))
    arc(cx - 31, cy + 61, 31, 31, 15, 160, (90, 55, 45), width=5)
    arc(cx + 31, cy + 61, 31, 31, 20, 165, (90, 55, 45), width=5)
    pieslice(cx, cy + 107, 34, 45, 0, 180, (244, 140, 160))
    thick_line((cx, cy + 78), (cx, cy + 128), 4, (214, 100, 125))

    # Big round eyes with double highlights — the cuteness core.
    for ex in (cx - 108, cx + 108):
        ellipse_box(ex - 40, cy - 168, ex + 40, cy - 82, (46, 30, 24))
        ellipse_box(ex - 15, cy - 156, ex + 9, cy - 130, (255, 255, 255))
        ellipse_box(ex + 6, cy - 116, ex + 20, cy - 102, (255, 255, 255))
    # Rosy cheeks and eyebrow dots.
    ellipse_box(cx - 196, cy - 66, cx - 106, cy - 6, (248, 168, 158))
    ellipse_box(cx + 106, cy - 66, cx + 196, cy - 6, (248, 168, 158))
    ellipse_box(cx - 128, cy - 208, cx - 88, cy - 186, (150, 98, 58))
    ellipse_box(cx + 88, cy - 208, cx + 128, cy - 186, (150, 98, 58))

    # Collar with a golden heart tag.
    for y in range((cy + 132) * S, (cy + 164) * S):
        fill_span(y, (cx - 150) * S, (cx + 150) * S - 1, (224, 84, 96))
    hx, hy = cx, cy + 180
    polygon([(hx, hy + 26), (hx - 26, hy), (hx - 13, hy - 16), (hx, hy - 4),
             (hx + 13, hy - 16), (hx + 26, hy)], (255, 196, 64))

    # Floating hearts and sparkles drifting around the puppy.
    heart(120, 210, 26, (244, 120, 150))
    heart(838, 300, 21, (244, 120, 150))
    heart(862, 648, 17, (255, 170, 190))
    for sx, sy in ((150, 420), (820, 520), (90, 640)):
        polygon([(sx, sy - 16), (sx + 4, sy - 4), (sx + 16, sy), (sx + 4, sy + 4),
                 (sx, sy + 16), (sx - 4, sy + 4), (sx - 16, sy), (sx - 4, sy - 4)],
                (255, 255, 255))


def downscale():
    out = bytearray(SIZE * SIZE * 3)
    for y in range(SIZE):
        for x in range(SIZE):
            r = g = b = 0
            for dy in range(S):
                for dx in range(S):
                    i = ((y * S + dy) * W + (x * S + dx)) * 3
                    r += buf[i]
                    g += buf[i + 1]
                    b += buf[i + 2]
            j = (y * SIZE + x) * 3
            n = S * S
            out[j:j + 3] = bytes((r // n, g // n, b // n))
    return out


def save_png(pixels, path):
    raw = bytearray()
    for y in range(SIZE):
        raw.append(0)
        raw += pixels[y * SIZE * 3:(y + 1) * SIZE * 3]

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = b"\x89PNG\r\n\x1a\n"
    png += chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 2, 0, 0, 0))
    png += chunk(b"IDAT", zlib.compress(bytes(raw), 6))
    png += chunk(b"IEND", b"")
    with open(path, "wb") as fh:
        fh.write(png)


def main() -> None:
    draw_puppy()
    pixels = downscale()
    os.makedirs("/output", exist_ok=True)
    save_png(pixels, "/output/entry.png")


if __name__ == "__main__":
    main()
