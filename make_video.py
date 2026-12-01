#!/usr/bin/env python3
"""Make a 12s, 1280x720 video recommending @hammsyyh_.

Three 4-second scenes, dark navy background with drifting dots and a
sliding accent bar. Rendered frame-by-frame with PIL, encoded by ffmpeg.
"""
import math
import random
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1280, 720
FPS = 30
DUR = 12
OUT = sys.argv[1] if len(sys.argv) > 1 else "hammsyyh.mp4"

FONT_BIG = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_MED = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

BG = (11, 18, 32)
ACCENT = (56, 189, 248)   # sky blue
ACCENT2 = (52, 211, 153)  # mint
WHITE = (245, 247, 250)
MUTED = (148, 163, 184)

random.seed(7)
DOTS = [(random.uniform(0, W), random.uniform(0, H),
         random.uniform(6, 26), random.uniform(0.15, 0.5),
         random.uniform(4, 14)) for _ in range(46)]

SCENES = [
    # (start_s, main_text, sub_text, main_size, sub_size)
    (0, "AI agents are moving fast.", "New agents ship every single day.", 64, 32),
    (4, "One feed keeps up.", "@hammsyyh_", 64, 96),
    (8, "AI agents · Web3 · crypto", "Follow @hammsyyh_", 58, 64),
]


def fade(t, start, length=4.0):
    """0..1 in, hold, out over a scene."""
    x = t - start
    if x < 0.5:
        return x / 0.5
    if x > length - 0.5:
        return max(0.0, (length - x) / 0.5)
    return 1.0


def draw_centered(dr, cx, y, text, font, fill):
    w = dr.textlength(text, font=font)
    dr.text((cx - w / 2, y), text, font=font, fill=fill)
    return w


def frame(t):
    img = Image.new("RGB", (W, H), BG)
    dr = ImageDraw.Draw(img, "RGBA")
    # drifting dots
    for (x0, y0, r, a, speed) in DOTS:
        x = (x0 + t * speed) % W
        y = y0 + 8 * math.sin(t * 0.7 + x0)
        dr.ellipse([x - r, y - r, x + r, y + r],
                   fill=ACCENT + (int(255 * a * 0.35),))
    # sliding accent bar at the bottom
    bx = int(((t * 90) % (W + 400)) - 200)
    dr.rectangle([bx, H - 14, bx + 400, H - 6], fill=ACCENT2 + (220,))
    # current scene
    start, main, sub, ms, ss = next(s for s in reversed(SCENES) if t >= s[0])
    a = fade(t, start)
    if a <= 0:
        return img
    alpha = int(255 * a)
    big = ImageFont.truetype(FONT_BIG, ms)
    med = ImageFont.truetype(FONT_MED, ss)
    big2 = ImageFont.truetype(FONT_BIG, ss)
    if start == 4:  # scene 2: handle is the hero line
        draw_centered(dr, W // 2, 250, main, big, WHITE + (alpha,))
        draw_centered(dr, W // 2, 360, sub, big2, ACCENT + (alpha,))
    elif start == 8:  # scene 3: topic line + follow call
        draw_centered(dr, W // 2, 250, main, big, WHITE + (alpha,))
        draw_centered(dr, W // 2, 370, sub, big2, ACCENT2 + (alpha,))
    else:
        draw_centered(dr, W // 2, 280, main, big, WHITE + (alpha,))
        draw_centered(dr, W // 2, 380, sub, med, MUTED + (alpha,))
    return img


def main():
    cmd = ["ffmpeg", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20",
           "-movflags", "+faststart", OUT]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE,
                            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    for i in range(FPS * DUR):
        proc.stdin.write(frame(i / FPS).tobytes())
    proc.stdin.close()
    proc.wait()
    if proc.returncode != 0:
        raise SystemExit(f"ffmpeg failed ({proc.returncode})")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
