"""Make the lab picture at the top of the profile README.

The 6 source stills show 1 simulated lab: first in plain white, then lit for
each of the 5 studies that share its instruments. They come from
https://github.com/di-omics/autonomous-lab-instruments/tree/main/functional-units/stills

    python3 assets/make_hero.py path/to/functional-units/stills

Writes 2 files next to this script (needs Pillow). The area around the room is
transparent, so the picture sits on GitHub's light and dark pages alike.

    lab.webp         a slow fade through the 5 studies, played twice, ending on white
    lab-still.webp   the white still, for readers who ask for reduced motion
"""
import pathlib
import sys

from PIL import Image, ImageChops, ImageDraw, ImageFilter

OUT = pathlib.Path(__file__).resolve().parent
CROP = (60, 4, 2340, 896)   # trims the empty border of the 2400 x 932 stills
SIZE = (1710, 669)          # twice the width of the README column
HOLD_MS, WHITE_MS, STEP_MS, STEPS = 2600, 1800, 80, 6


def room_mask(im):
    """White outside the room becomes 0, the room itself 255, with a soft edge."""
    flat = im.convert("L").point(lambda v: 255 if v >= 250 else 0)
    w, h = flat.size
    for corner in ((0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)):
        if flat.getpixel(corner) == 255:
            ImageDraw.floodfill(flat, corner, 128)
    room = flat.point(lambda v: 0 if v == 128 else 255)
    return room.filter(ImageFilter.MinFilter(3))   # drops the 1 px white fringe


def main(folder):
    raw = [Image.open(pathlib.Path(folder) / f"wide-{i}.webp").convert("RGB") for i in range(6)]
    mask = room_mask(raw[0])
    for im in raw[1:]:                              # keep only what is room in every still
        mask = ImageChops.lighter(mask, room_mask(im))
    mask = mask.crop(CROP).resize(SIZE, Image.LANCZOS)

    def finish(im):
        im = im.crop(CROP).resize(SIZE, Image.LANCZOS)
        im.putalpha(mask)
        return im

    stills = [finish(im) for im in raw]
    order = [0, 1, 2, 3, 4, 5, 0]
    frames, times = [], []
    for a, b in zip(order, order[1:]):
        frames.append(stills[a])
        times.append(WHITE_MS if a == 0 else HOLD_MS)
        for s in range(1, STEPS):
            t = s / STEPS
            frames.append(Image.blend(stills[a], stills[b], t * t * (3 - 2 * t)))
            times.append(STEP_MS)
    frames.append(stills[0])
    times.append(WHITE_MS)
    frames[0].save(OUT / "lab.webp", save_all=True, append_images=frames[1:], duration=times,
                   loop=2, quality=70, alpha_quality=90, method=6,
                   kmin=1, kmax=1)   # every frame whole: no seams
    stills[0].save(OUT / "lab-still.webp", quality=88, method=6)
    for name in ("lab.webp", "lab-still.webp"):
        print(name, (OUT / name).stat().st_size // 1024, "KB")
    print(len(frames), "frames,", sum(times) / 1000, "s a loop")


if __name__ == "__main__":
    main(sys.argv[1])
