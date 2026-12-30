#!/usr/bin/env python3
"""Generate a 512x512 comic-style PNG avatar for the expert package (no external deps)."""

import math
import struct
import sys
import zlib
from pathlib import Path

SIZE = 512
BG = (58, 76, 168, 255)
BG_LIGHT = (92, 116, 224, 255)
WHITE = (252, 253, 255, 255)
INK = (36, 48, 96, 255)
ACCENT = (255, 196, 74, 255)
GREEN = (66, 199, 142, 255)


def new_canvas():
    return [[BG + (0,)] * 0 for _ in range(0)]  # placeholder unused


def make_buffer():
    return [bytearray([BG[0], BG[1], BG[2], 255]) * SIZE for _ in range(SIZE)]


def set_px(buf, x, y, color):
    if 0 <= x < SIZE and 0 <= y < SIZE:
        buf[y][x * 4:x * 4 + 4] = bytes(color)


def fill_circle(buf, cx, cy, r, color):
    for y in range(max(0, int(cy - r)), min(SIZE, int(cy + r) + 1)):
        for x in range(max(0, int(cx - r)), min(SIZE, int(cx + r) + 1)):
            if (x - cx) ** 2 + (y - cy) ** 2 <= r * r:
                set_px(buf, x, y, color)


def fill_round_rect(buf, x0, y0, x1, y1, r, color):
    for y in range(max(0, int(y0)), min(SIZE, int(y1) + 1)):
        for x in range(max(0, int(x0)), min(SIZE, int(x1) + 1)):
            dx = max(x0 + r - x, 0, x - (x1 - r))
            dy = max(y0 + r - y, 0, y - (y1 - r))
            if dx * dx + dy * dy <= r * r:
                set_px(buf, x, y, color)


def thick_line(buf, x0, y0, x1, y1, width, color):
    steps = int(max(abs(x1 - x0), abs(y1 - y0)) * 2) + 1
    r = width / 2
    for i in range(steps + 1):
        t = i / steps
        fill_circle(buf, x0 + (x1 - x0) * t, y0 + (y1 - y0) * t, r, color)


def checkmark(buf, cx, cy, scale=1.0):
    thick_line(buf, cx - 14 * scale, cy, cx - 3 * scale, cy + 11 * scale, 8 * scale, GREEN)
    thick_line(buf, cx - 3 * scale, cy + 11 * scale, cx + 17 * scale, cy - 12 * scale, 8 * scale, GREEN)


def sparkle(buf, cx, cy, r, color):
    thick_line(buf, cx - r, cy, cx + r, cy, 5, color)
    thick_line(buf, cx, cy - r, cx, cy + r, 5, color)


def render(out: Path) -> None:
    buf = make_buffer()
    # soft halo
    fill_circle(buf, 256, 256, 232, BG_LIGHT)
    # white checklist card
    fill_round_rect(buf, 110, 96, 372, 416, 28, INK)
    fill_round_rect(buf, 118, 104, 364, 408, 24, WHITE)
    # header bar
    fill_round_rect(buf, 142, 132, 252, 154, 10, ACCENT)
    # three checklist rows
    for i, cy in enumerate((208, 272, 336)):
        fill_round_rect(buf, 142, cy - 20, 184, cy + 20, 12, (231, 238, 250, 255))
        checkmark(buf, 163, cy, 0.85)
        fill_round_rect(buf, 202, cy - 9, 326 - i * 24, cy + 9, 8, (203, 214, 236, 255))
    # magnifying glass overlapping bottom-right
    fill_circle(buf, 344, 330, 58, INK)
    fill_circle(buf, 344, 330, 48, (238, 246, 255, 255))
    fill_circle(buf, 344, 330, 38, (255, 255, 255, 255))
    thick_line(buf, 386, 372, 430, 416, 22, INK)
    checkmark(buf, 344, 330, 1.25)
    # sparkles
    sparkle(buf, 88, 152, 18, ACCENT)
    sparkle(buf, 426, 146, 14, WHITE)

    raw = b"".join(b"\x00" + bytes(row) for row in buf)

    def chunk(tag, data):
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (
        b"\x89PNG\r\n\x1a\n"
        + chunk(b"IHDR", struct.pack(">IIBBBBB", SIZE, SIZE, 8, 6, 0, 0, 0))
        + chunk(b"IDAT", zlib.compress(raw, 9))
        + chunk(b"IEND", b"")
    )
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(png)
    print(f"avatar: {out} ({len(png)} bytes)")


if __name__ == "__main__":
    dest = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("avatars/expert.png")
    render(dest)
