"""
Turn the character paintings into what the game shows.

    python scripts/make_characters.py            # everything
    python scripts/make_characters.py julian     # one character
    python scripts/make_characters.py badges     # only the round team pictures

Input: one green-screen painting per pose (assets/raw/char-<who>-<pose>.png,
from scripts/gen_art.py) and, for the dog, a short film of him on a green
screen (work/veo-dirk-<clip>.mp4, from scripts/gen_video.py).

Output, in assets/clean/:
    char_<who>_<pose>.png        one cut-out picture per pose
    dirk_<clip>.jpg + _alpha.png a film strip: all frames in one grid
    characters.json              how they fit together
    team_<team>.png              the two of a team together in one rope frame:
                                 its button on the title screen ("Spelen met:")
    angler_<boy>.png             his face in a round game button: in James &
                                 Boaz, the button that swaps who fishes

What "fit together" means
  * Every pose of one boy is a separate painting, so he is never drawn at
    exactly the same size or place twice. The script finds his SEAT (the
    tackle box) in each pose and scales and shifts the pose until the
    seats coincide. In the game a change of pose then reads as the boy
    moving, not as the picture jumping.
  * A boy who stands (Boaz beside James, James beside Boaz) has no seat;
    his boots are measured instead (`STANDERS`: how to tell them).
  * Each pose with a rod gets the position of the rod's TIP: the game ties
    the fishing line to it.
  * All positions in characters.json are in output pixels, relative to the
    character's anchor: the bottom-left corner of the seat, or the ground
    between the feet. `bodyHeight` is how tall the character is in those
    pixels, so the game can show him at any size.

A sheet per character is written to work/ (check-<who>.jpg): every pose on
the common ground line, with the anchor and the rod tip marked.
"""

import json
import subprocess
import sys
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage, signal

sys.path.insert(0, str(Path(__file__).resolve().parent))
from chroma import bleed, key_green, screen_of      # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "assets" / "raw"
CLEAN = ROOT / "assets" / "clean"
WORK = ROOT / "work"

OUT_SCALE = 0.4           # output pixels per pixel of a painting (the game shows a
                          # boy about 250 px tall; more would only cost memory)
BOY_POSES = ["ready", "castback", "castfwd", "wait", "wait2", "bite", "reel", "reel2", "cheer"]

# A boy on a seat: `seat` is a piece of the tackle box in his "ready"
# painting that his legs never cover (left, top, right, bottom in px).
BOYS = {
    # (Julian painted again in December 2026, a little more like himself:
    # the front of his green box with the fish and leaf stickers.)
    "julian": dict(seat=(90, 830, 345, 958)),
    "james":  dict(seat=(254, 742, 559, 953)),
    # Boaz with the rod (December 2026), on his red tackle box: its front
    # with the fish sticker (his legs rest on the lid, his boots are to the
    # right of it).
    "boazrod": dict(seat=(218, 835, 420, 998)),
    # Ollie, Julian's little brother, on his yellow box (December 2026): its
    # front with the fish sticker, under the blue lid.
    "ollierod": dict(seat=(262, 805, 490, 940)),
}
BOAZ_POSES = ["watch", "look", "point", "cheer"]


def red_boots(rgba):
    r, g, b = (rgba[..., i].astype(np.int16) for i in range(3))
    return (r > 140) & (r - g > 70) & (r - b > 70) & (rgba[..., 3] > 128)


def green_boots(rgba):
    """James's dark green rubber boots (not his blue jeans, grey jacket, brown hair)."""
    r, g, b = (rgba[..., i].astype(np.int16) for i in range(3))
    return (g - b > 16) & (g >= r - 6) & (r < 150) & (g < 160) & (rgba[..., 3] > 128)


# The boys who stand beside the angler: their boots (where they stand), and
# how each pose is scaled to the first. Boaz's red boots are the same in
# every painting, so their area says it; James's muddy olive boots are not
# found as surely, so his scales were set by eye on the check sheet --
# upright he is equally tall in "look" and "point", and his head the same
# size throughout (December 2026).
STANDERS = {
    "boaz": dict(boots=red_boots),
    "jamesbuddy": dict(boots=green_boots,
                       scales={"watch": 1.0, "look": 0.91, "point": 0.92, "cheer": 0.92}),
    # Ollie beside Julian, Julian beside Ollie (December 2026): brown boots,
    # like their khaki or navy shorts too much to find by colour -- they
    # stand on the lowest point of the figure, scales by eye.
    "olliebuddy": dict(scales={"watch": 1.05, "look": 1.0, "point": 1.0, "cheer": 1.0}),
    "julianbuddy": dict(scales={"watch": 1.0, "look": 1.0, "point": 1.0, "cheer": 1.0}),
}

# The dog's clips: frames per second kept, and the height he is stored at.
DIRK_CLIPS = {"idle": dict(fps=10)}
DIRK_HEIGHT = 170


def load_keyed(path):
    rgba = key_green(np.asarray(Image.open(path).convert("RGB")))
    return np.clip(rgba, 0, 255).astype(np.uint8)


def gray_on_grey(rgba):
    """Luminance of a cut-out laid on mid-grey (so the background is neutral)."""
    a = rgba[..., 3:4].astype(np.float32) / 255.0
    rgb = rgba[..., :3].astype(np.float32) * a + 128.0 * (1.0 - a)
    return rgb @ np.array([0.299, 0.587, 0.114], dtype=np.float32)


def locate(template, image, scales):
    """
    Find `template` in `image` (both grey), trying it at several sizes.
    Returns (score, scale, x, y) of the best match; x, y is the top-left
    corner of the match in the image.
    """
    best = (-1.0, 1.0, 0, 0)
    for s in scales:
        size = (max(8, round(template.shape[1] * s)), max(8, round(template.shape[0] * s)))
        t = np.asarray(Image.fromarray(template).resize(size, Image.BILINEAR), dtype=np.float32)
        if t.shape[0] >= image.shape[0] or t.shape[1] >= image.shape[1]:
            continue
        t = (t - t.mean()).astype(np.float64)
        ones = np.ones_like(t)
        num = signal.fftconvolve(image, t[::-1, ::-1], mode="valid")
        s1 = signal.fftconvolve(image, ones, mode="valid")
        s2 = signal.fftconvolve(image * image, ones, mode="valid")
        var = s2 - s1 * s1 / t.size
        # A flat patch (plain background) matches nothing: without this its
        # near-zero variance would blow the score up.
        flat = var < t.size * 100.0
        ncc = num / (np.sqrt(np.where(flat, 1.0, var)) * np.sqrt((t * t).sum()))
        ncc[flat] = -1.0
        y, x = np.unravel_index(np.argmax(ncc), ncc.shape)
        if ncc[y, x] > best[0]:
            best = (float(ncc[y, x]), s, int(x), int(y))
    return best


def body_mask(alpha):
    """The figure without thin things such as the rod."""
    solid = ndimage.binary_opening(alpha > 128, iterations=5)
    return solid if solid.any() else alpha > 128


def place(rgba, scale, shift):
    """Scale a cut-out and return it cropped, with where its corner ended up."""
    img = Image.fromarray(rgba, "RGBA")
    size = (max(1, round(img.width * scale)), max(1, round(img.height * scale)))
    img = img.convert("RGBa").resize(size, Image.LANCZOS).convert("RGBA")
    box = img.getchannel("A").point(lambda v: 255 if v > 12 else 0).getbbox()
    img = img.crop(box)
    return img, (box[0] + shift[0], box[1] + shift[1])


def make_boy(name, meta):
    spec = BOYS[name]
    master = load_keyed(RAW / f"char-{name}-ready.png")
    left, top, right, bottom = spec["seat"]
    half = 0.5
    def small(rgba):
        g = Image.fromarray(gray_on_grey(rgba).astype(np.uint8))
        return np.asarray(g.resize((round(g.width * half), round(g.height * half)), Image.BILINEAR),
                          dtype=np.float64)
    template = small(master)[round(top * half):round(bottom * half),
                             round(left * half):round(right * half)].astype(np.uint8)

    poses, tiles = {}, []
    body_height = None
    for pose in BOY_POSES:
        src = RAW / f"char-{name}-{pose}.png"
        if not src.exists():
            print(f"[skip] {src.name} not found")
            continue
        rgba = load_keyed(src)
        if pose == "ready":
            score, s, x, y = 1.0, 1.0, left, top
        else:
            score, s, x, y = locate(template, small(rgba), np.linspace(0.7, 1.4, 29))
            x, y = x / half, y / half
        # Bring this pose's seat onto the master's: scale by 1/s, then shift.
        # Anchor = bottom-left corner of the seat piece, which becomes (0, 0).
        scale = OUT_SCALE / s
        anchor = (x * scale, (y + (bottom - top) * s) * scale)
        img, corner = place(rgba, scale, (-anchor[0], -anchor[1]))
        alpha = np.asarray(img.getchannel("A"))
        body = body_mask(alpha)
        cy, cx = ndimage.center_of_mass(body)
        ys, xs = np.nonzero(alpha > 128)
        far = np.argmax((xs - cx) ** 2 + (ys - cy) ** 2)
        tip = (int(xs[far]) + corner[0], int(ys[far]) + corner[1])
        if pose == "ready":
            rows = np.nonzero(body.any(axis=1))[0]
            body_height = int(rows.max() - rows.min())
        out = CLEAN / f"char_{name}_{pose}.png"
        img.save(out, "PNG", optimize=True)
        poses[pose] = dict(file=out.name, w=img.width, h=img.height,
                           ox=round(corner[0]), oy=round(corner[1]), tip=[round(tip[0]), round(tip[1])])
        tiles.append((pose, img, corner, tip, score, s))
        print(f"[ok]   {out.name}  {img.width}x{img.height}  seat match {score:.2f} at x{s:.2f}")
    meta[name] = dict(bodyHeight=body_height, poses=poses)
    check_sheet(name, tiles)


def make_stander(name, meta):
    boots = STANDERS[name].get("boots")
    scales = STANDERS[name].get("scales")
    poses, tiles = {}, []
    base_area, body_height = None, None
    for pose in BOAZ_POSES:
        src = RAW / f"char-{name}-{pose}.png"
        if not src.exists():
            print(f"[skip] {src.name} not found")
            continue
        rgba = load_keyed(src)
        solid = rgba[..., 3] > 128
        if boots:
            red = boots(rgba)
        else:
            # The feet: what there is of him in his lowest rows.
            rows = np.nonzero(solid.any(axis=1))[0]
            red = solid.copy()
            red[:rows.max() - round((rows.max() - rows.min()) * 0.06)] = False
        if base_area is None:
            base_area = red.sum()
        s = scales[pose] if scales else float(np.sqrt(red.sum() / base_area))
        scale = OUT_SCALE / s
        ys, xs = np.nonzero(red)
        ground = ys.max() if not scales else np.nonzero(solid.any(axis=1))[0].max()
        anchor = (xs.mean() * scale, ground * scale)          # the ground between his boots
        img, corner = place(rgba, scale, (-anchor[0], -anchor[1]))
        if body_height is None:
            body_height = img.height
        out = CLEAN / f"char_{name}_{pose}.png"
        img.save(out, "PNG", optimize=True)
        poses[pose] = dict(file=out.name, w=img.width, h=img.height,
                           ox=round(corner[0]), oy=round(corner[1]))
        tiles.append((pose, img, corner, None, 1.0, s))
        print(f"[ok]   {out.name}  {img.width}x{img.height}  boots x{s:.2f}")
    meta[name] = dict(bodyHeight=body_height, poses=poses)
    check_sheet(name, tiles)


def make_dirk(meta):
    clips = {}
    body_height = None
    for clip, spec in DIRK_CLIPS.items():
        src = WORK / f"veo-dirk-{clip}.mp4"
        if not src.exists():
            print(f"[skip] {src.relative_to(ROOT)} not found")
            continue
        probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                "stream=width,height", "-of", "csv=p=0", str(src)],
                               check=True, capture_output=True, text=True).stdout.strip().split(",")
        width, height = int(probe[0]), int(probe[1])
        raw = subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-r", str(spec["fps"]),
                              "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                             check=True, capture_output=True).stdout
        frames = np.frombuffer(raw, dtype=np.uint8).reshape(-1, height, width, 3)
        # The clip ends on its first frame again: leave that double out.
        frames = frames[:-1]
        screen = screen_of(frames[0].astype(np.float32))
        keyed = [np.clip(key_green(f, screen), 0, 255).astype(np.uint8) for f in frames]
        seen = np.max([k[..., 3] for k in keyed], axis=0) > 40
        seen = ndimage.binary_opening(seen, iterations=2)
        ys, xs = np.nonzero(seen)
        pad = 6
        box = (max(0, xs.min() - pad), max(0, ys.min() - pad),
               min(width, xs.max() + pad), min(height, ys.max() + pad))
        first = keyed[0][box[1]:box[3], box[0]:box[2], 3] > 128
        rows = np.nonzero(first.any(axis=1))[0]
        scale = DIRK_HEIGHT / (rows.max() - rows.min())
        fw, fh = round((box[2] - box[0]) * scale), round((box[3] - box[1]) * scale)
        cols = int(np.ceil(np.sqrt(len(keyed) * fh / fw)))
        grid_rows = int(np.ceil(len(keyed) / cols))
        colour = Image.new("RGB", (cols * fw, grid_rows * fh), (128, 128, 128))
        matte = Image.new("RGBA", (cols * fw, grid_rows * fh), (255, 255, 255, 0))
        for i, k in enumerate(keyed):
            cell = Image.fromarray(k[box[1]:box[3], box[0]:box[2]], "RGBA")
            cell = cell.convert("RGBa").resize((fw, fh), Image.LANCZOS).convert("RGBA")
            arr = np.asarray(cell)
            at = ((i % cols) * fw, (i // cols) * fh)
            colour.paste(Image.fromarray(bleed(arr).astype(np.uint8), "RGB"), at)
            white = np.full_like(arr, 255)
            white[..., 3] = arr[..., 3]
            matte.paste(Image.fromarray(white, "RGBA"), at)
        colour.save(CLEAN / f"dirk_{clip}.jpg", "JPEG", quality=88, optimize=True)
        matte.save(CLEAN / f"dirk_{clip}_alpha.png", "PNG", optimize=True)
        cols_first = np.nonzero(first.any(axis=0))[0]
        if body_height is None:
            body_height = DIRK_HEIGHT
        clips[clip] = dict(rgb=f"dirk_{clip}.jpg", alpha=f"dirk_{clip}_alpha.png",
                           fw=fw, fh=fh, cols=cols, count=len(keyed), fps=spec["fps"],
                           # anchor: the ground under the middle of the dog
                           ox=-round((cols_first.min() + cols_first.max()) / 2 * scale),
                           oy=-round(rows.max() * scale))
        kb = ((CLEAN / f"dirk_{clip}.jpg").stat().st_size
              + (CLEAN / f"dirk_{clip}_alpha.png").stat().st_size) // 1024
        print(f"[ok]   dirk_{clip}: {len(keyed)} frames of {fw}x{fh} in a "
              f"{colour.width}x{colour.height} grid, {kb} kB")
    meta["dirk"] = dict(bodyHeight=body_height, clips=clips)


# Round, rope-framed pictures made from the figures (the frame is
# assets/clean/ui-ring.png, see scripts/make_ui.py):
#   team_<team>.png   the two who fish together, side by side in ONE frame
#                     (shoulder to shoulder: the faces do not overlap): the
#                     team's button on the title screen
# Per head: who, pose or clip, the share of the figure's height that is
# head, and where it goes in the picture -- centre x, centre y and size, as
# shares of the picture's side. The first is behind, the last in front.
BADGES = {
    # (Since December 2026 with Ollie: the brothers side by side, Dirk in front.)
    "julian": [("julian", "ready", 0.31, 0.32, 0.34, 0.52),
               ("ollierod", "ready", 0.30, 0.70, 0.40, 0.46),
               ("dirk", "idle", 0.47, 0.52, 0.78, 0.44)],
    "guest": [("james", "ready", 0.31, 0.29, 0.45, 0.60),
              ("boaz", "look", 0.30, 0.72, 0.50, 0.56)],
}
# Whoever plays as a visitor ("Gast") has no face: one frame with a grey
# silhouette (assets/raw/ui-guest.png), the whole badge drained of colour.
VISITOR = "visitor"
VISITOR_PICTURE = "ui-guest"
BELOW_HEAD = 0.6         # how much more than the head is shown, as a share of its height
FACE_PX = 300            # a framed picture (the title screen shows a team's about
                         # 180 px high, which is 290 on an iPad's screen)


def figure_picture(meta, who, pose):
    """A figure's cut-out picture as it was written to assets/clean/."""
    entry = meta.get(who, {})
    if "poses" in entry:
        return Image.open(CLEAN / entry["poses"][pose]["file"]).convert("RGBA")
    clip = entry["clips"][pose]
    frame = Image.open(CLEAN / clip["rgb"]).convert("RGB").crop((0, 0, clip["fw"], clip["fh"]))
    frame.putalpha(Image.open(CLEAN / clip["alpha"]).getchannel("A").crop((0, 0, clip["fw"], clip["fh"])))
    return frame


def framed(size, fill):
    """
    A picture in the rope ring, `size` px across. `fill(side)` returns the
    square RGBA picture, `side` px, that goes inside the ring.
    """
    ring = Image.open(CLEAN / "ui-ring.png").convert("RGBA")
    alpha = np.asarray(ring.getchannel("A"))
    cy, cx = alpha.shape[0] // 2, alpha.shape[1] // 2
    hole = int(np.argmax(alpha[cy, cx:] > 128))          # centre -> inner edge of the ring
    scale = size / max(ring.size)
    ring = ring.resize((round(ring.width * scale), round(ring.height * scale)), Image.LANCZOS)
    radius = hole * scale + 5                            # tuck the picture under the ring
    side = round(radius * 2)
    ss = 4
    disc = Image.new("L", (side * ss, side * ss), 0)
    ImageDraw.Draw(disc).ellipse([0, 0, side * ss - 1, side * ss - 1], fill=255)
    disc = disc.resize((side, side), Image.LANCZOS)
    inside = fill(side).convert("RGBA")
    inside.putalpha(Image.fromarray(np.minimum(np.asarray(inside.getchannel("A")), np.asarray(disc))))
    out = Image.new("RGBA", ring.size, (0, 0, 0, 0))
    out.alpha_composite(inside, (round(ring.width / 2 - side / 2), round(ring.height / 2 - side / 2)))
    out.alpha_composite(ring)
    return out


def head_box(img, share):
    """The square around a figure's head: (left, top, right, bottom) in its picture."""
    alpha = np.asarray(img.getchannel("A"))
    body = ndimage.binary_opening(alpha > 128, iterations=6)      # without the rod
    rows = np.nonzero(body.any(axis=1))[0]
    top, height = rows.min(), rows.max() - rows.min()
    cols = np.nonzero(body[top:top + round(height * share)].any(axis=0))[0]
    size = max(cols.max() - cols.min(), height * share) * 1.12
    cx, cy = (cols.min() + cols.max()) / 2, top + height * share * 0.5
    return [round(v) for v in (cx - size / 2, cy - size / 2, cx + size / 2, cy + size / 2)]


def together(heads):
    """
    `fill` for framed(): heads close together against a summer sky.
    `heads`: [(picture, share, x, y, size)], see BADGES.
    """
    def fill(side):
        picture = Image.new("RGBA", (side, side), (150, 205, 240, 255))
        for img, share, cx, cy, size in heads:
            width = round(side * size)
            # The head, and below it as much of the shoulders and chest as
            # it takes to run off the bottom of the frame.
            left, top, right, bottom = head_box(img, share)
            bottom += round((bottom - top) * BELOW_HEAD)
            head = img.crop((left, top, right, bottom)).convert("RGBa").resize(
                (width, round(width * (1 + BELOW_HEAD))), Image.LANCZOS)
            layer = Image.new("RGBA", (side, side), (0, 0, 0, 0))
            layer.paste(head.convert("RGBA"), (round(side * cx - width / 2), round(side * cy - width / 2)))
            picture.alpha_composite(layer)
        return picture
    return fill


def whole_picture(path):
    """`fill` for framed(): a square picture as it is."""
    img = Image.open(path).convert("RGB")
    side = min(img.size)
    left, top = (img.width - side) // 2, (img.height - side) // 2
    img = img.crop((left, top, left + side, top + side))
    return lambda size: img.resize((size, size), Image.LANCZOS).convert("RGBA")


def greyed(img):
    """The picture without its colour (and a touch lighter): "nobody in particular"."""
    alpha = img.getchannel("A")
    grey = np.asarray(img.convert("L"), dtype=np.float64)
    grey = np.clip(grey * 0.92 + 26, 0, 255).astype(np.uint8)
    out = Image.merge("RGB", [Image.fromarray(grey)] * 3)
    out.putalpha(alpha)
    return out


def make_badges(meta):
    if not (CLEAN / "ui-ring.png").exists():
        print("[skip] badges: assets/clean/ui-ring.png not found (python scripts/make_ui.py)")
        return
    for team, heads in BADGES.items():
        # (Since December 2026 a painted portrait of the team, as on the
        # title screen -- assets/raw/ui-team-<id>.png; else the heads of the
        # game's figures.)
        portrait = RAW / f"ui-team-{team}.png"
        if portrait.exists():
            badge = framed(FACE_PX, whole_picture(portrait))
            badge.save(CLEAN / f"team_{team}.png", "PNG", optimize=True)
            print(f"[ok]   team_{team}.png  {badge.width}x{badge.height}  (painted portrait)")
            continue
        if any(who not in meta for who, *_ in heads):
            continue
        badge = framed(FACE_PX, together(
            [(figure_picture(meta, who, pose), share, x, y, size) for who, pose, share, x, y, size in heads]))
        badge.save(CLEAN / f"team_{team}.png", "PNG", optimize=True)
        print(f"[ok]   team_{team}.png  {badge.width}x{badge.height}")

    picture = RAW / f"{VISITOR_PICTURE}.png"
    if picture.exists():
        badge = greyed(framed(FACE_PX, whole_picture(picture)))
        badge.save(CLEAN / f"team_{VISITOR}.png", "PNG", optimize=True)
        print(f"[ok]   team_{VISITOR}.png  {badge.width}x{badge.height}")
    else:
        print(f"[skip] team_{VISITOR}.png: {picture.relative_to(ROOT)} not found")


# The faces on the button that swaps who holds the rod: the boy you swap TO
# (FishingScene). Cut from the big original picture (assets/raw/), so the
# face stays sharp: `centre` and `head` are the middle of his head and its
# height (hair to chin), in that picture's px; the head fills HEAD_FILL of
# the round window, in the middle.
FACES = {
    "james": dict(raw="char-james-ready", centre=(522, 272), head=232),
    "boaz": dict(raw="char-boazrod-ready", centre=(360, 252), head=252),
    "julian": dict(raw="char-julian-ready", centre=(335, 320), head=186),
    "ollie": dict(raw="char-ollierod-ready", centre=(440, 255), head=210),
}
HEAD_FILL = 0.86
FACE_SKY = (150, 205, 240)
FACE_BUTTON_PX = 330       # the game shows it 110 px across: three times that


def face_window(face, side):
    """The boy's head, `side` px square, against the summer sky."""
    spec = FACES[face]
    rgba = load_keyed(RAW / f"{spec['raw']}.png")
    img = Image.fromarray(rgba, "RGBA")
    half = spec["head"] / HEAD_FILL / 2
    cx, cy = spec["centre"]
    head = img.crop((round(cx - half), round(cy - half), round(cx + half), round(cy + half)))
    head = head.convert("RGBa").resize((side, side), Image.LANCZOS).convert("RGBA")
    # (No green left from the green screen in the hair: green never above
    # the middle of red and blue by much -- skin, hair and sky keep theirs.)
    px = np.asarray(head).astype(np.int16).copy()
    px[..., 1] = np.minimum(px[..., 1], (px[..., 0] + px[..., 2]) // 2 + 30)
    head = Image.fromarray(px.astype(np.uint8), "RGBA")
    picture = Image.new("RGBA", (side, side), FACE_SKY + (255,))
    picture.alpha_composite(head)
    return picture


def make_angler_faces(meta):
    base_path = CLEAN / "icon-float.png"
    if not base_path.exists():
        print("[skip] angler faces: assets/clean/icon-float.png not found")
        return
    for face, spec in FACES.items():
        if not (RAW / f"{spec['raw']}.png").exists():
            continue
        base = Image.open(base_path).convert("RGBA")
        w, h = base.size
        # The inner silver ring: going out from the middle, the first light,
        # colourless pixels.
        arr = np.asarray(base).astype(np.int16)
        cy, cx = h // 2, w // 2
        r = 0
        for x in range(cx, w):
            pr, pg, pb, pa = arr[cy, x]
            if pa > 128 and min(pr, pg, pb) > 150 and max(pr, pg, pb) - min(pr, pg, pb) < 60:
                r = x - cx
                break
        radius = r - 3
        side = radius * 2
        inside = face_window(face, side)
        ss = 4
        disc = Image.new("L", (side * ss, side * ss), 0)
        ImageDraw.Draw(disc).ellipse([0, 0, side * ss - 1, side * ss - 1], fill=255)
        disc = disc.resize((side, side), Image.LANCZOS)
        inside.putalpha(disc)
        base.alpha_composite(inside, (cx - radius, cy - radius))
        base = base.resize((FACE_BUTTON_PX, round(FACE_BUTTON_PX * h / w)), Image.LANCZOS)
        out = CLEAN / f"angler_{face}.png"
        base.save(out, "PNG", optimize=True)
        print(f"[ok]   {out.name}  {base.width}x{base.height}  (ring at {r}px of {w})")


def check_sheet(name, tiles):
    """All poses on one ground line, anchor (red) and rod tip (blue) marked."""
    if not tiles:
        return
    WORK.mkdir(exist_ok=True)
    left = min(c[0] for _, _, c, _, _, _ in tiles)
    top = min(c[1] for _, _, c, _, _, _ in tiles)
    right = max(c[0] + i.width for _, i, c, _, _, _ in tiles)
    bottom = max(c[1] + i.height for _, i, c, _, _, _ in tiles)
    cw, ch = round(right - left) + 20, round(bottom - top) + 40
    cols = min(3, len(tiles))
    sheet = Image.new("RGB", (cols * cw, -(-len(tiles) // cols) * ch), (70, 110, 150))
    draw = ImageDraw.Draw(sheet)
    for k, (pose, img, corner, tip, score, s) in enumerate(tiles):
        x0, y0 = (k % cols) * cw + 10 - round(left), (k // cols) * ch + 30 - round(top)
        sheet.paste(img, (x0 + round(corner[0]), y0 + round(corner[1])), img)
        draw.line([(x0 - 30, y0), (x0 + 250, y0)], fill=(255, 60, 60), width=2)
        draw.ellipse([x0 - 5, y0 - 5, x0 + 5, y0 + 5], fill=(255, 60, 60))
        if tip:
            draw.ellipse([x0 + tip[0] - 7, y0 + tip[1] - 7, x0 + tip[0] + 7, y0 + tip[1] + 7],
                         outline=(60, 160, 255), width=3)
        draw.text(((k % cols) * cw + 8, (k // cols) * ch + 6), f"{pose}  match {score:.2f}  x{s:.2f}",
                  fill=(255, 255, 255))
    sheet.thumbnail((1800, 1800), Image.LANCZOS)
    sheet.save(WORK / f"check-{name}.jpg", quality=88)


def main():
    known = list(BOYS) + list(STANDERS) + ["dirk"]
    names = sys.argv[1:] or known
    if names == ["badges"]:
        names = []                       # only the pictures made from the figures
    if set(names) - set(known):
        sys.exit(f"unknown character(s): {', '.join(sorted(set(names) - set(known)))}  (known: {', '.join(known)})")
    out = CLEAN / "characters.json"
    meta = json.loads(out.read_text(encoding="utf-8")) if out.exists() else {}
    for name in names:
        if name in BOYS:
            make_boy(name, meta)
        elif name in STANDERS:
            make_stander(name, meta)
        else:
            make_dirk(meta)
    make_badges(meta)
    make_angler_faces(meta)
    out.write_text(json.dumps(meta, indent=1) + "\n", encoding="utf-8")
    print(f"[ok]   {out.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
