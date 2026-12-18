"""make_capture_animation.py — Lecture 2 animation: how a camera captures a colour photo and a phone screen shows it.

Scenes: 1 light through the lens, 2 colour filter on each cell, 3 each cell fills like a bucket (voltage),
4 ADC turns voltage into 0-255, 5 the Bayer mosaic (real photo), 6 one mosaic splits into 3 planes with gaps,
7 green gaps filled by averaging neighbours, 8 red and blue gaps the same way (worked numbers),
9 the 3 full planes join into one colour photo, 10 numbers travel by cable, 11 one pixel = 3 tiny lights on a
phone screen (sub-pixels), 12 every pixel lights up, then a 5-second summary of the whole chain.
Follows the lecturer's SOP for teaching animations (19 Dec 2026): 12 steps of 6-10 s, 1920x1080, text >= 24 px, red only for
'current', 2-3 s pause on finished grids, last recap frame.

Usage:
  python3 make_capture_animation.py storyboard   # key frames + contact sheet (PNG)
  python3 make_capture_animation.py contact      # 6-frame contact sheet for review
  python3 make_capture_animation.py numbers      # every on-screen number, recomputed and checked
  python3 make_capture_animation.py check        # smallest text size on every half second (must be >= 24 px)
  python3 make_capture_animation.py video        # MP4, 1920x1080, 24 fps (needs ffmpeg)
Real photo: scikit-image 'coffee' (Rachel Michetti, CC0). No named real person is shown.
Watermark: the lecturer's own photo drawn as edges; set WATERMARK_PHOTO to a photo path, or it is skipped.
"""
import os, sys, subprocess, shutil
import numpy as np
import skf_style as S
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyBboxPatch, Polygon, Ellipse, Circle
from scipy.ndimage import convolve
from skimage import data, transform

S.setup()
HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.normpath(os.path.join(HERE, ".."))
FPS = 24
RC, GC, BC = "#E53935", "#43A047", "#1E88E5"     # filter colours (physical colours, not brand)
LIGHT_C = "#F2B705"                               # white/visible light drawn as warm yellow
COLS = {"R": RC, "G": GC, "B": BC}

# ---------- numbers used on screen (checked below) ----------
LEVELS = {"R": 0.80, "G": 0.55, "B": 0.32}        # how full each bucket gets (fraction of full)
FULL_V = 1.0                                     # full bucket = 1.0 V (simple teaching value)
def adc(v): return int(v / FULL_V * 255 + 0.5)    # 8-bit ADC, round half up
NUMS = {k: adc(v) for k, v in LEVELS.items()}
assert NUMS == {"R": 204, "G": 140, "B": 82}, NUMS

# ---------- real photo: coffee cup (CC0) ----------
_cof = data.coffee() / 255.0                                   # 400 x 600
PATCH = transform.resize(_cof[40:360, 140:460], (48, 48), anti_aliasing=True)  # small so each cell is visible
BIG = transform.resize(_cof[0:400, 100:500], (120, 120), anti_aliasing=True)

def bayer_masks(h, w):
    r = np.zeros((h, w)); g = np.zeros((h, w)); b = np.zeros((h, w))
    r[0::2, 0::2] = 1; g[0::2, 1::2] = 1; g[1::2, 0::2] = 1; b[1::2, 1::2] = 1
    return r, g, b

def mosaic(img):
    r, g, b = bayer_masks(*img.shape[:2])
    out = np.zeros_like(img)
    out[..., 0] = img[..., 0] * r; out[..., 1] = img[..., 1] * g; out[..., 2] = img[..., 2] * b
    return out

def demosaic(m):
    """Bilinear fill-in: each missing colour = average of the nearest cells that have it."""
    r, g, b = bayer_masks(*m.shape[:2])
    k_rb = np.array([[1, 2, 1], [2, 4, 2], [1, 2, 1]]) / 4.0
    k_g = np.array([[0, 1, 0], [1, 4, 1], [0, 1, 0]]) / 4.0
    out = np.zeros_like(m)
    for c, mask, k in ((0, r, k_rb), (1, g, k_g), (2, b, k_rb)):
        out[..., c] = convolve(m[..., c] * mask, k, mode="mirror")
    return np.clip(out, 0, 1)

# ---------- watermark: the lecturer's photo drawn as soft edges (pencil-sketch "dodge") ----------
PHOTO = os.environ.get("WATERMARK_PHOTO", "/mnt/project-files/personal-website/site/assets/photo.jpg")
def make_watermark(alpha=0.42):
    from skimage import io, color, filters, exposure
    g = exposure.equalize_adapthist(color.rgb2gray(io.imread(PHOTO)), clip_limit=0.02)
    sk = np.clip(g / (1 - filters.gaussian(1 - g, 6) + 1e-3), 0, 1)       # light areas -> white, edges -> dark
    h, w = g.shape; yy, xx = np.mgrid[:h, :w]
    d = ((xx - w * 0.49) / (w * 0.36)) ** 2 + ((yy - h * 0.45) / (h * 0.47)) ** 2
    mask = np.clip((1.05 - d) / 0.25, 0, 1)                               # soft oval, hides the tree bark
    ink = (1 - sk) * mask
    rgba = np.zeros((h, w, 4)); rgba[..., :3] = [int(S.NAVY[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    rgba[..., 3] = np.clip(ink * 1.6, 0, 1) * alpha
    return rgba
WATERMARK = make_watermark() if os.path.exists(PHOTO) else None

def watermark(fig):
    if WATERMARK is None: return
    a = fig.add_axes((0.905, 0.755, 0.075, 0.135)); a.imshow(WATERMARK); a.axis("off")

RAW = mosaic(PATCH)
FILLED = demosaic(RAW)
assert np.abs(FILLED - PATCH).mean() < 0.05          # fill-in is close to the real photo

# ---------- timeline ----------
SCENES = [  # key, seconds, step label, plain title, formal line
    ("light", 6, "Light", "Light from the scene comes in through the lens",
     "optics: the lens focuses light onto the image sensor"),
    ("filter", 7, "Filter", "A colour filter sits on top of every cell",
     "colour filter array (Bayer filter): each photosite sees one colour"),
    ("bucket", 7, "Bucket", "Each cell collects light, like a bucket collects rain",
     "photodiode: light → electric charge → voltage (here a full cell = 1.0 V)"),
    ("adc", 6, "ADC", "A converter turns each voltage into a number from 0 to 255",
     "analog-to-digital converter (ADC), 8 bits: number = round(voltage ÷ 1.0 V × 255)"),
    ("mosaic", 8, "Mosaic", "The cells form a mosaic: each cell knows only one colour",
     "Bayer pattern RGGB: 50% green, 25% red, 25% blue · the raw image"),
    ("split", 8, "Split", "One mosaic becomes 3 planes, each with gaps",
     "colour planes (channels) R, G, B · gaps = colours the cell did not measure"),
    ("fillg", 9, "Fill G", "Fill each green gap with the average of its green neighbours",
     "demosaicing by bilinear interpolation (average of the nearest same-colour cells)"),
    ("fillrb", 9, "Fill R,B", "Fill the red and blue gaps the same way",
     "demosaicing by bilinear interpolation: red and blue planes"),
    ("stack", 10, "Join", "Join the 3 full planes: every pixel now has 3 numbers",
     "RGB image = 3 arrays of the same size, stacked · pixel = (R, G, B)"),
    ("transfer", 7, "Cable", "The numbers travel by cable from the sensor to memory",
     "readout → data link (for example USB or MIPI) → frame stored in memory"),
    ("lights", 10, "Lights", "On a phone screen, one pixel = 3 tiny lights",
     "LCD / OLED: each pixel has 3 sub-pixels (R, G, B) · value 0 = off, 255 = fully on"),
    ("screen", 10, "Screen", "Every pixel does the same, and the photo appears",
     "additive colour: red, green and blue light mix in the eye"),
    ("summary", 5, "", "Light in, numbers in the middle, light out",
     "light → filter → bucket → number → mosaic → fill → join → cable → screen"),
]
STARTS = np.cumsum([0] + [s[1] for s in SCENES])
TOTAL = STARTS[-1]

def ease(p): return 0.5 - 0.5 * np.cos(np.pi * np.clip(p, 0, 1))
def seg(p, a, b): return np.clip((p - a) / (b - a), 0, 1)

STEP_SCENES = [sc for sc in SCENES if sc[0] != "summary"]
def steps_bar(fig, cur):
    n = len(STEP_SCENES)
    for i, sc in enumerate(STEP_SCENES):
        x = 0.03 + i * (0.94 / n)
        col = S.RED if i == cur else (S.NAVY if i < cur else S.LIGHT)
        tc = S.WHITE if i <= cur else S.GREY
        fig.patches.append(FancyBboxPatch((x, 0.915), 0.94 / n - 0.01, 0.055, boxstyle="round,pad=0,rounding_size=0.01",
                                          transform=fig.transFigure, facecolor=col, edgecolor="none"))
        fig.text(x + (0.94 / n - 0.01) / 2, 0.9425, f"{i + 1} {sc[2]}", ha="center", va="center", fontsize=12,
                 color=tc, fontweight="bold")

def header(fig, cur):
    steps_bar(fig, cur)
    fig.text(0.03, 0.845, SCENES[cur][3], ha="left", va="center", fontsize=27, fontweight="bold", color=S.NAVY)
    fig.text(0.03, 0.79, SCENES[cur][4], ha="left", va="center", fontsize=15, color=S.GREY)
    fig.text(0.97, 0.02, "Computer Vision (PEC-AIML701B) · Unit 1 · Lecture 2 · SKF", ha="right", fontsize=12, color=S.GREY)

def canvas(fig):
    ax = fig.add_axes((0.03, 0.06, 0.94, 0.68))
    ax.set_xlim(0, 100); ax.set_ylim(0, 50); ax.axis("off")
    return ax

def arrow(ax, x1, y1, x2, y2, c, lw=3, head=True):
    if head:
        ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="-|>", color=c, lw=lw, mutation_scale=22))
    else:
        ax.plot([x1, x2], [y1, y2], color=c, lw=lw, solid_capstyle="round")

# ---------- scene drawings (p = 0..1 inside the scene) ----------
def sc_light(fig, ax, p):
    ax.imshow(BIG, extent=(2, 24, 14, 36))
    ax.text(13, 10.5, "the scene", ha="center", fontsize=17, color=S.NAVY, fontweight="bold")
    ax.add_patch(Ellipse((50, 25), 3.2, 26, facecolor=S.NAVY_T, edgecolor=S.NAVY, lw=2))
    ax.text(50, 8.5, "lens", ha="center", fontsize=17, color=S.NAVY, fontweight="bold")
    ax.add_patch(Rectangle((82, 13), 3, 24, facecolor="#9AA3B5", edgecolor=S.NAVY, lw=2))
    for k, c in enumerate([RC, GC, BC, GC, RC, GC, BC, GC]):
        ax.add_patch(Rectangle((81.2, 13 + k * 3), 0.8, 3, facecolor=c, edgecolor="none"))
    ax.text(83.5, 8.5, "sensor", ha="center", fontsize=17, color=S.NAVY, fontweight="bold")
    ax.text(83.5, 5.5, "(filters on its face)", ha="center", fontsize=12, color=S.GREY)
    srcs = [(24, 33), (24, 25), (24, 17)]
    dsts = [(81, 17), (81, 25), (81, 33)]
    for (sx, sy), (dx, dy) in zip(srcs, dsts):
        mid = (50, sy * 0.35 + 25 * 0.65)
        a = ease(seg(p, 0.0, 0.5)); b = ease(seg(p, 0.45, 0.95))
        x1 = sx + (mid[0] - sx) * a; y1 = sy + (mid[1] - sy) * a
        ax.plot([sx, x1], [sy, y1], color=LIGHT_C, lw=3)
        if b > 0:
            x2 = mid[0] + (dx - mid[0]) * b; y2 = mid[1] + (dy - mid[1]) * b
            ax.plot([mid[0], x2], [mid[1], y2], color=LIGHT_C, lw=3)
    if p > 0.95:
        ax.text(66, 44, "A sharp, upside-down picture lands on the sensor.", ha="center", fontsize=16, color=S.NAVY)

CELL_X = {"R": 25, "G": 50, "B": 75}
CELL_W = 14
def cells(ax, fill=None, volts=False):
    for k, x in CELL_X.items():
        ax.add_patch(Rectangle((x - CELL_W / 2, 26), CELL_W, 3, facecolor=COLS[k], edgecolor=S.NAVY, lw=1.5))
        ax.add_patch(Rectangle((x - CELL_W / 2 + 1, 5), CELL_W - 2, 20, facecolor=S.WHITE, edgecolor=S.NAVY, lw=2))
        if fill is not None and fill[k] > 0:
            ax.add_patch(Rectangle((x - CELL_W / 2 + 1, 5), CELL_W - 2, 20 * fill[k], facecolor=COLS[k], alpha=0.55, edgecolor="none"))
        name = {"R": "red", "G": "green", "B": "blue"}[k]
        ax.text(x - CELL_W / 2 - 1.2, 27.5, f"{name}\nfilter", ha="right", va="center", fontsize=12, color=S.GREY)
        if volts:
            ax.text(x, 1.5, f"{LEVELS[k]:.2f} V", ha="center", va="center", fontsize=20, fontweight="bold", color=S.NAVY)

def sc_filter(fig, ax, p):
    cells(ax)
    a = ease(seg(p, 0.0, 0.45)); b = ease(seg(p, 0.5, 0.95))
    for k, x in CELL_X.items():
        for j, (kk, off) in enumerate((("R", -3.5), ("G", 0), ("B", 3.5))):
            y_top = 48; y_f = 29.5
            y = y_top - (y_top - y_f) * a
            arrow(ax, x + off, y_top, x + off, y, COLS[kk], lw=3, head=a > 0.05)
            if a >= 1 and kk == k and b > 0:
                arrow(ax, x + off, 26, x + off, 26 - 14 * b, COLS[kk], lw=3)
            if a >= 1 and kk != k and p > 0.55:
                ax.text(x + off, 31, "×", ha="center", va="center", fontsize=18, color=S.GREY, fontweight="bold")
    ax.text(5, 44, "white light =\nred + green + blue", ha="left", va="center", fontsize=13, color=S.GREY)
    if p > 0.6:
        ax.text(97, 15, "Each cell sees\nonly one colour.", ha="right", va="center", fontsize=17, color=S.NAVY, fontweight="bold")

def sc_bucket(fig, ax, p):
    f = ease(seg(p, 0.05, 0.6))
    cells(ax, fill={k: v * f for k, v in LEVELS.items()}, volts=p > 0.65)
    for k, x in CELL_X.items():
        for off in (-3, 0, 3):
            arrow(ax, x + off, 40, x + off, 30, COLS[k], lw=2.5)
    ax.text(97, 40, "More light\n= fuller cell\n= higher voltage", ha="right", va="center", fontsize=16, color=S.NAVY, fontweight="bold")
    ax.text(97, 25, "full cell = 1.0 V", ha="right", va="center", fontsize=13, color=S.GREY)

def sc_adc(fig, ax, p):
    ax.add_patch(FancyBboxPatch((42, 10), 16, 30, boxstyle="round,pad=0.4,rounding_size=1.2", facecolor=S.NAVY, edgecolor="none"))
    ax.text(50, 28, "ADC", ha="center", va="center", fontsize=30, color=S.WHITE, fontweight="bold")
    ax.text(50, 19, "voltage\n→ number", ha="center", va="center", fontsize=13, color=S.WHITE)
    for i, k in enumerate("RGB"):
        y = 38 - i * 12
        ax.text(14, y, f"{LEVELS[k]:.2f} V", ha="center", va="center", fontsize=22, fontweight="bold", color=COLS[k])
        t = ease(seg(p, 0.1 + 0.25 * i, 0.35 + 0.25 * i))
        arrow(ax, 22, y, 22 + 18 * t, y, S.NAVY_M, lw=2.5, head=t > 0.05)
        if t >= 1:
            arrow(ax, 60, y, 72, y, S.NAVY_M, lw=2.5)
            ax.text(80, y, f"{NUMS[k]}", ha="center", va="center", fontsize=30, fontweight="bold", color=COLS[k])
            ax.text(90, y, f"= {LEVELS[k]:.2f} × 255", ha="left", va="center", fontsize=12, color=S.GREY)
    ax.text(50, 3.5, "0 V → 0 (black)        1.0 V → 255 (brightest)", ha="center", fontsize=14, color=S.GREY)

def img_ax(fig, rect, im, title=None, sub=None):
    a = fig.add_axes(rect); a.imshow(im, interpolation="nearest"); a.set_xticks([]); a.set_yticks([])
    for sp in a.spines.values(): sp.set_visible(True); sp.set_color(S.NAVY); sp.set_linewidth(2)
    if title: a.set_title(title, fontsize=17, color=S.NAVY, fontweight="bold", pad=8)
    if sub: a.text(0.5, -0.07, sub, transform=a.transAxes, ha="center", va="top", fontsize=12, color=S.GREY)
    return a

def sc_mosaic(fig, ax, p):
    # left: 8x8 Bayer grid appearing cell by cell; right: what the sensor really gives (real photo)
    n = 6; shown = int(np.clip(seg(p, 0.0, 0.4), 0, 1) * n * n + 0.5)
    grid = np.ones((n, n, 3))
    lab = np.empty((n, n), dtype=object)
    for r in range(n):
        for c in range(n):
            k = "R" if (r % 2 == 0 and c % 2 == 0) else ("B" if (r % 2 == 1 and c % 2 == 1) else "G")
            lab[r, c] = k
            if r * n + c < shown:
                grid[r, c] = hexrgb(COLS[k])
    a = img_ax(fig, (0.10, 0.14, 0.27, 0.48), grid, "The filter mosaic (6×6)", "Every 2×2 block: 1 red, 2 green, 1 blue")
    for r in range(n):
        for c in range(n):
            if r * n + c < shown:
                a.text(c, r, lab[r, c], ha="center", va="center", fontsize=15, color="white", fontweight="bold")
    if p > 0.4:
        a.text(0.5, -0.17, "9 red · 18 green · 9 blue", transform=a.transAxes, ha="center", va="top", fontsize=14, color=S.NAVY, fontweight="bold")
    if p > 0.5:
        img_ax(fig, (0.60, 0.14, 0.27, 0.48), RAW, "What the sensor gives", "real photo: each cell has one colour only")
        fig.text(0.485, 0.38, "→", fontsize=48, color=S.NAVY, ha="center", va="center")
    if p > 0.75:
        fig.text(0.735, 0.04, "Next: how do we get all 3 colours at every cell?", ha="center", fontsize=14, color=S.NAVY, fontweight="bold")

# ---------- worked numbers for split / fill / stack: a real 6x6 corner of the photo ----------
GN = 6
KIND = np.array([["R" if (r % 2 == 0 and c % 2 == 0) else ("B" if (r % 2 == 1 and c % 2 == 1) else "G")
                  for c in range(GN)] for r in range(GN)])
TRUE6 = np.round(PATCH[20:26, 20:26] * 255).astype(int)            # 6x6x3, 0..255
MOS6 = np.where(KIND == "R", TRUE6[..., 0], np.where(KIND == "G", TRUE6[..., 1], TRUE6[..., 2]))
PLANE_IDX = {"R": 0, "G": 1, "B": 2}

def fill_plane(k):
    """Each gap = average of the measured same-colour cells in its 3x3 neighbourhood (rounded)."""
    meas = KIND == k
    out = np.where(meas, MOS6, 0).astype(int)
    for r in range(GN):
        for c in range(GN):
            if not meas[r, c]:
                nb = [MOS6[i, j] for i in range(r - 1, r + 2) for j in range(c - 1, c + 2)
                      if 0 <= i < GN and 0 <= j < GN and meas[i, j]]
                out[r, c] = int(np.floor(np.mean(nb) + 0.5))
    return out
FULL = {k: fill_plane(k) for k in "RGB"}
COLOR6 = np.stack([FULL["R"], FULL["G"], FULL["B"]], axis=-1)
# worked example 1: green missing at a red cell (2,2) -> 4 neighbours up/down/left/right
G_T, G_NB = (2, 2), [(1, 2), (3, 2), (2, 1), (2, 3)]
assert KIND[G_T] == "R" and all(KIND[q] == "G" for q in G_NB)
assert FULL["G"][G_T] == int(np.floor(np.mean([MOS6[q] for q in G_NB]) + 0.5))
# worked example 2: red missing at a blue cell (3,3) -> 4 corner neighbours
R_T, R_NB = (3, 3), [(2, 2), (2, 4), (4, 2), (4, 4)]
assert KIND[R_T] == "B" and all(KIND[q] == "R" for q in R_NB)
assert FULL["R"][R_T] == int(np.floor(np.mean([MOS6[q] for q in R_NB]) + 0.5))
assert (KIND == "R").sum() == 9 and (KIND == "G").sum() == 18 and (KIND == "B").sum() == 9
assert np.abs(COLOR6 - TRUE6).mean() < 20            # filled values stay close to the real photo

def hexrgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255

def grid_ax(fig, rect, title=None, fs=12, title_c=S.NAVY):
    a = fig.add_axes(rect); a.set_xlim(0, GN); a.set_ylim(GN, 0); a.set_aspect("equal"); a.axis("off")
    if title: a.set_title(title, fontsize=15, color=title_c, fontweight="bold", pad=6)
    return a

def draw_cells(a, k, status, fs=12, hl=None, nb=(), newval=None):
    """status per cell: 0 gap, 1 measured, 2 filled in. k = 'M' (mosaic) or 'R'/'G'/'B' (one plane)."""
    for r in range(GN):
        for c in range(GN):
            kk = KIND[r, c] if k == "M" else k
            st = None if status is None else status[r, c]
            if k == "M":
                v, fc, tc, al = MOS6[r, c], COLS[kk], "white", 1.0
            elif st == 1:
                v, fc, tc, al = FULL[k][r, c], COLS[kk], "white", 1.0
            elif st == 2:
                v, fc, tc, al = FULL[k][r, c], COLS[kk], S.NAVY, 0.35
            else:
                v, fc, tc, al = None, "white", S.GREY, 1.0
            a.add_patch(Rectangle((c, r), 1, 1, facecolor=fc, alpha=al, edgecolor="none"))
            a.add_patch(Rectangle((c, r), 1, 1, facecolor="none", edgecolor="#CBD0DA", lw=1))
            a.text(c + 0.5, r + 0.52, "?" if v is None else str(v), ha="center", va="center", fontsize=fs,
                   color=tc, fontweight="bold")
    for (r, c) in nb:
        a.add_patch(Rectangle((c + 0.06, r + 0.06), 0.88, 0.88, facecolor="none", edgecolor=LIGHT_C, lw=4))
    if hl is not None:
        r, c = hl
        a.add_patch(Rectangle((c + 0.04, r + 0.04), 0.92, 0.92, facecolor="none", edgecolor="#111827", lw=4.5))

def plane_status(k, frac=1.0, done=()):
    """measured cells = 1; gaps filled in reading order up to frac (and any cell in done) = 2."""
    st = (KIND == k).astype(int)
    gaps = [(r, c) for r in range(GN) for c in range(GN) if st[r, c] == 0]
    for q in gaps[:int(round(frac * len(gaps)))]: st[q] = 2
    for q in done: st[q] = 2
    return st

def sc_split(fig, ax, p):
    a = grid_ax(fig, (0.04, 0.16, 0.225, 0.40), "One mosaic (6×6 cells)")
    draw_cells(a, "M", None)
    a.text(3, 6.55, "real numbers from the photo", ha="center", va="top", fontsize=12, color=S.GREY)
    xs = (0.37, 0.575, 0.78)
    names = {"R": "Red plane", "G": "Green plane", "B": "Blue plane"}
    for i, k in enumerate("RGB"):
        q = seg(p, 0.12 + i * 0.18, 0.30 + i * 0.18)
        if q <= 0: continue
        b = grid_ax(fig, (xs[i], 0.20, 0.17, 0.302), names[k], fs=12, title_c=COLS[k])
        st = (KIND == k).astype(int)
        draw_cells(b, k, st, fs=12)
        cnt = int((KIND == k).sum())
        b.text(3, 6.45, f"{cnt} of 36 known", ha="center", va="top", fontsize=12, color=S.NAVY, fontweight="bold")
    if p > 0.12:
        fig.text(0.318, 0.36, "→", fontsize=44, color=S.NAVY, ha="center", va="center")
    if p > 0.72:
        fig.text(0.5, 0.05, "Each plane keeps only the cells of its own colour. The ? are the gaps.",
                 ha="center", fontsize=16, color=S.NAVY, fontweight="bold")

def formula(fig, lines, x=0.475, y0=0.60):
    for i, (txt, kw) in enumerate(lines):
        fig.text(x, y0 - i * 0.075, txt, ha="center", va="center", **kw)

def sc_fill(fig, ax, p):
    T = 18.0; s = p * T                                   # work in seconds inside the scene
    PLAIN = dict(fontsize=16, color=S.NAVY)
    BIGF = dict(fontsize=19, color=S.NAVY, fontweight="bold", family="DejaVu Sans Mono")
    # ---- part A (0 .. 8.8 s): green plane, gap at a red cell; 2 s pause on the finished grid ----
    gv = [MOS6[q] for q in G_NB]; gx = FULL["G"][G_T]
    a = grid_ax(fig, (0.03, 0.10, 0.25, 0.444), "Green plane", fs=13, title_c=GC)
    if s < 4.6:
        st = plane_status("G", 0.0, done=[G_T] if s > 4.2 else [])
    else:
        st = plane_status("G", np.clip((s - 4.6) / 2.0, 0, 1), done=[G_T])
    show_hl = 1.0 < s < 6.6
    draw_cells(a, "G", st, fs=13, hl=G_T if show_hl else None, nb=G_NB if show_hl else ())
    if s > 6.6:
        a.text(3, 6.4, "green: all 36 known", ha="center", va="top", fontsize=13, color=S.NAVY, fontweight="bold")
    # ---- part B (9 .. 18 s): red plane, gap at a blue cell; pause at the end ----
    if s > 9.0:
        b = grid_ax(fig, (0.72, 0.10, 0.25, 0.444), "Red plane", fs=13, title_c=RC)
        if s < 13.2:
            st = plane_status("R", 0.0, done=[R_T] if s > 12.8 else [])
        else:
            st = plane_status("R", np.clip((s - 13.2) / 2.0, 0, 1), done=[R_T])
        show_hl = 9.6 < s < 15.2
        draw_cells(b, "R", st, fs=13, hl=R_T if show_hl else None, nb=R_NB if show_hl else ())
        if s > 15.2:
            b.text(3, 6.4, "red: all 36 known", ha="center", va="top", fontsize=13, color=S.NAVY, fontweight="bold")
    # ---- middle: the rule, with real numbers ----
    if 1.0 < s <= 9.0:
        L = [("Green is missing at this red cell.", PLAIN),
             ("Take its 4 green neighbours", PLAIN),
             ("(up, down, left, right) and average:", PLAIN)]
        if s > 2.0: L.append((f"({gv[0]} + {gv[1]} + {gv[2]} + {gv[3]}) ÷ 4", BIGF))
        if s > 3.2: L.append((f"= {gx}", dict(BIGF, fontsize=24)))
        formula(fig, L)
    elif s > 9.6:
        rv = [MOS6[q] for q in R_NB]; rx = FULL["R"][R_T]
        L = [("Red is missing at this blue cell.", PLAIN),
             ("Take its 4 red neighbours", PLAIN),
             ("(the 4 corners) and average:", PLAIN)]
        if s > 10.6: L.append((f"({rv[0]} + {rv[1]} + {rv[2]} + {rv[3]}) ÷ 4", BIGF))
        if s > 11.8: L.append((f"= {rx}", dict(BIGF, fontsize=24)))
        if s > 15.2:
            L = [("At a green cell, red = average", PLAIN), ("of its 2 red neighbours.", PLAIN),
                 ("", PLAIN), ("Blue is filled the same way.", dict(PLAIN, fontweight="bold")),
                 ("Now all 3 planes are full.", dict(PLAIN, fontweight="bold"))]
        formula(fig, L)
    for x0, al, txt in ((0.31, 1.0, "measured by the sensor"), (0.52, 0.35, "filled in (lighter)")):
        fig.patches.append(Rectangle((x0, 0.072), 0.016, 0.028, transform=fig.transFigure, facecolor=GC, alpha=al, edgecolor="none"))
        fig.text(x0 + 0.022, 0.086, txt, ha="left", va="center", fontsize=12, color=S.GREY)

def sc_stack(fig, ax, p):
    T = 12.0; s = p * T
    names = {"R": "Red", "G": "Green", "B": "Blue"}
    r0, c0 = G_T; rgb = COLOR6[r0, c0]
    xs = (0.025, 0.22, 0.415); W6 = 0.18
    for i, k in enumerate("RGB"):
        a = grid_ax(fig, (xs[i], 0.30, W6, W6 * 16 / 9), names[k] + " (full)", fs=12, title_c=COLS[k])
        draw_cells(a, k, plane_status(k, 1.0), fs=12, hl=G_T if s > 1.2 else None)
        if s > 2.2 + i * 0.8:
            fig.text(xs[i] + W6 / 2, 0.24, f"{k} = {rgb[i]}", ha="center", fontsize=16, color=COLS[k], fontweight="bold",
                     family="DejaVu Sans Mono")
    if s > 1.2:
        fig.text(0.31, 0.70, "the same cell in all 3 planes", ha="center", fontsize=13, color=S.GREY)
    if s > 4.8:
        fig.text(0.31, 0.15, f"one pixel = ({rgb[0]}, {rgb[1]}, {rgb[2]})", ha="center", fontsize=18,
                 color=S.NAVY, fontweight="bold", family="DejaVu Sans Mono")
        fig.text(0.622, 0.46, "→", fontsize=44, color=S.NAVY, ha="center", va="center")
        c = fig.add_axes((0.65, 0.33, 0.15, 0.2667)); c.imshow(COLOR6 / 255.0, interpolation="nearest")
        c.set_xticks([]); c.set_yticks([])
        for sp in c.spines.values(): sp.set_color(S.NAVY); sp.set_linewidth(2)
        c.set_title("Colour (6×6)", fontsize=15, color=S.NAVY, fontweight="bold", pad=6)
        c.add_patch(Rectangle((c0 - 0.46, r0 - 0.46), 0.92, 0.92, facecolor="none", edgecolor="#111827", lw=3.5))
    if s > 7.0:
        img_ax(fig, (0.825, 0.33, 0.15, 0.2667), FILLED, "Whole photo", None)
        fig.text(0.90, 0.27, "same idea, every cell", ha="center", fontsize=13, color=S.GREY)
    if s > 8.5:
        fig.text(0.8125, 0.15, "3 arrays of numbers = 1 colour photo", ha="center", fontsize=16, color=S.NAVY, fontweight="bold")

PIX = tuple(int(v) for v in COLOR6[G_T])                   # the pixel we built: (238, 175, 131)

def sc_transfer(fig, ax, p):
    ax.add_patch(FancyBboxPatch((3, 12), 20, 26, boxstyle="round,pad=0.3,rounding_size=1", facecolor="#2E5E3E", edgecolor=S.NAVY, lw=2))
    ax.add_patch(Rectangle((8, 19), 10, 10, facecolor="#9AA3B5", edgecolor=S.WHITE, lw=1.5))
    for k in range(4):          # k = row from the top, j = column: RGGB
        for j in range(4):
            c = (RC if j % 2 == 0 else GC) if k % 2 == 0 else (GC if j % 2 == 0 else BC)
            ax.add_patch(Rectangle((9 + j * 2, 26 - k * 2), 2, 2, facecolor=c, edgecolor="none"))
    ax.text(13, 8, "sensor board", ha="center", fontsize=17, color=S.NAVY, fontweight="bold")
    ax.plot([23, 72], [25, 25], color=S.NAVY_M, lw=6, solid_capstyle="round")
    ax.text(47.5, 19.5, "cable", ha="center", fontsize=15, color=S.GREY)
    # the pixel we just built travels first: 238, 175, 131 (in its colours), then it repeats
    for i, (v, cc) in enumerate(zip(PIX, (RC, GC, BC))):
        u = (p * 2.0) % 1.0                                  # the 3 numbers move as one group, in order
        x = 30 + u * 17 + i * 10
        ax.text(x, 28.5, str(v), ha="center", fontsize=16, color=cc, fontweight="bold", family="DejaVu Sans Mono")
    ax.text(47.5, 36, f"the pixel we just built: {PIX}", ha="center", fontsize=15, color=S.NAVY, fontweight="bold",
            family="DejaVu Sans Mono")
    if p > 0.5:
        ax.text(47.5, 14.5, "then every other pixel, row by row", ha="center", fontsize=13, color=S.GREY)
    ax.add_patch(FancyBboxPatch((72, 8), 25, 34, boxstyle="round,pad=0.3,rounding_size=1", facecolor=S.LIGHT, edgecolor=S.NAVY, lw=2))
    ax.text(84.5, 4, "computer or phone", ha="center", fontsize=17, color=S.NAVY, fontweight="bold")
    ax.text(84.5, 38.5, "memory", ha="center", fontsize=13, color=S.GREY)
    m = fig.add_axes((0.775, 0.20, 0.155, 0.32))
    shown = BIG.copy(); h = shown.shape[0]
    rows = int(ease(seg(p, 0.1, 0.95)) * h)
    shown[rows:] = 1.0
    m.imshow(shown, interpolation="nearest"); m.set_xticks([]); m.set_yticks([])
    for sp in m.spines.values(): sp.set_color(S.NAVY_M)

PURE = {"R": np.array([1.0, 0.13, 0.13]), "G": np.array([0.13, 1.0, 0.25]), "B": np.array([0.2, 0.45, 1.0])}

def subpixel_image(rgb, cell=9):
    """Each pixel -> 3 vertical stripes (R, G, B); stripe brightness = value / 255; thin dark gaps."""
    h, w = rgb.shape[:2]
    out = np.zeros((h * cell, w * cell, 3)) + 0.03
    sw = cell // 3
    for r in range(h):
        for c in range(w):
            for j, k in enumerate("RGB"):
                v = rgb[r, c, j] / 255.0
                out[r * cell:(r + 1) * cell - 1, c * cell + j * sw:c * cell + (j + 1) * sw - 1] = PURE[k] * v + 0.03
    return np.clip(out, 0, 1)

def sc_lights(fig, ax, p):
    T = 12.0; s = p * T
    # left: the 3 numbers arrive
    fig.text(0.13, 0.66, "one pixel arrives", ha="center", fontsize=15, color=S.GREY)
    for i, (v, k) in enumerate(zip(PIX, "RGB")):
        if s > 0.4 + i * 0.5:
            fig.text(0.13, 0.55 - i * 0.11, f"{k} = {v}", ha="center", va="center", fontsize=24, color=COLS[k],
                     fontweight="bold", family="DejaVu Sans Mono")
    if s > 2.0:
        fig.text(0.27, 0.44, "→", fontsize=48, color=S.NAVY, ha="center", va="center")
    # middle: one screen pixel = 3 sub-pixels, glowing up to their value
    z = fig.add_axes((0.335, 0.21, 0.27, 0.50)); z.set_xlim(0, 3); z.set_ylim(0, 3.2); z.axis("off")
    z.add_patch(Rectangle((0, 0), 3, 3.2, facecolor="#0B1220"))
    glow = np.clip((s - 2.4) / 2.0, 0, 1)
    for j, k in enumerate("RGB"):
        v = PIX[j] / 255.0 * glow
        z.add_patch(Rectangle((0.12 + j, 0.45), 0.76, 2.5, facecolor=PURE[k] * v + 0.04, edgecolor="#374151", lw=1))
        z.text(0.5 + j, 0.2, str(int(round(PIX[j] * glow))), ha="center", va="center", fontsize=16, color="white",
               fontweight="bold", family="DejaVu Sans Mono")
    # right: the eye mixes them
    if s > 5.0:
        fig.text(0.70, 0.44, "→", fontsize=48, color=S.NAVY, ha="center", va="center")
        fig.patches.append(Rectangle((0.76, 0.30), 0.18, 0.32, transform=fig.transFigure, facecolor=np.array(PIX) / 255,
                                     edgecolor=S.NAVY, lw=2))
        fig.text(0.85, 0.27, "from your seat, the eye\nmixes them into one colour", ha="center", va="top", fontsize=13, color=S.NAVY)
    if s > 7.5:
        ex = [((255, 0, 0), "red"), ((255, 255, 255), "white"), ((0, 0, 0), "black")]
        fig.text(0.03, 0.12, "0 = light off, 255 = fully on:", ha="left", va="center", fontsize=14, color=S.NAVY, fontweight="bold")
        for i, (v, name) in enumerate(ex):
            x = 0.26 + i * 0.245
            fig.patches.append(Rectangle((x, 0.095), 0.035, 0.05, transform=fig.transFigure, facecolor=np.array(v) / 255,
                                         edgecolor=S.NAVY, lw=1.5))
            fig.text(x + 0.045, 0.12, f"{v} {name}", ha="left", va="center", fontsize=13, color=S.NAVY,
                     family="DejaVu Sans Mono")

PHONE_IMG = transform.resize(_cof[40:360, 140:460], (160, 160), anti_aliasing=True)   # same crop as PATCH
def sc_screen(fig, ax, p):
    T = 10.0; s = p * T
    # phone
    fig.patches.append(FancyBboxPatch((0.05, 0.09), 0.20, 0.62, boxstyle="round,pad=0,rounding_size=0.025",
                                      transform=fig.transFigure, facecolor="#1F2937", edgecolor=S.NAVY, lw=2, zorder=-5))
    ph = fig.add_axes((0.062, 0.20, 0.176, 0.313)); ph.set_xticks([]); ph.set_yticks([])
    rows = int(np.clip(s / 1.5, 0, 1) * 160)
    img = np.zeros_like(PHONE_IMG) + 0.02; img[:rows] = PHONE_IMG[:rows]
    ph.imshow(img, interpolation="nearest")
    fig.text(0.15, 0.05, "phone screen", ha="center", fontsize=14, color=S.NAVY, fontweight="bold")
    # where the 6x6 piece sits (PATCH rows/cols 20..26 of 48)
    y0, x0, sz = 20 / 48 * 160, 20 / 48 * 160, 6 / 48 * 160
    if s > 2.0:
        ph.add_patch(Rectangle((x0, y0), sz, sz, facecolor="none", edgecolor="white", lw=2.5))
        fig.text(0.33, 0.43, "→", fontsize=44, color=S.NAVY, ha="center", va="center")
        z = fig.add_axes((0.37, 0.14, 0.30, 0.533)); z.set_xticks([]); z.set_yticks([])
        z.imshow(subpixel_image(COLOR6), interpolation="nearest")
        for sp in z.spines.values(): sp.set_color(S.NAVY); sp.set_linewidth(2)
        z.set_title("Zoom: our 6×6 piece, sub-pixels", fontsize=15, color=S.NAVY, fontweight="bold", pad=6)
        r, c = G_T
        z.add_patch(Rectangle((c * 9 - 0.5, r * 9 - 0.5), 9, 9, facecolor="none", edgecolor="white", lw=3))
    if s > 5.0:
        m = fig.add_axes((0.74, 0.14, 0.22, 0.391)); m.set_xticks([]); m.set_yticks([])
        m.imshow(COLOR6 / 255.0, interpolation="nearest")
        for sp in m.spines.values(): sp.set_color(S.NAVY); sp.set_linewidth(2)
        m.set_title("What your eye sees", fontsize=15, color=S.NAVY, fontweight="bold", pad=6)
        fig.text(0.85, 0.10, "each 3 lights → one colour", ha="center", fontsize=13, color=S.GREY)
    if s > 7.0:
        fig.text(0.52, 0.06, "Every pixel: 3 numbers → 3 lights.", ha="center", fontsize=16, color=S.NAVY, fontweight="bold")

CHAIN = [("light", "through the lens"), ("filter", "R, G or B"), ("bucket", "0.80 V"), ("number", "204"),
         ("mosaic", "RGGB"), ("fill", "average"), ("join", str(PIX).replace(" ", "")), ("cable", "to memory"),
         ("screen", "3 lights")]
def sc_summary(fig, ax, p):
    s = p * 5.0
    n = len(CHAIN); w = 0.094; gap = (0.94 - n * w) / (n - 1)
    for i, (word, sub) in enumerate(CHAIN):
        if s < 0.15 + i * 0.22: break
        x = 0.03 + i * (w + gap)
        col = S.NAVY
        fig.patches.append(FancyBboxPatch((x, 0.46), w, 0.11, boxstyle="round,pad=0,rounding_size=0.012",
                                          transform=fig.transFigure, facecolor=col, edgecolor="none"))
        fig.text(x + w / 2, 0.515, word, ha="center", va="center", fontsize=17, color="white", fontweight="bold")
        fig.text(x + w / 2, 0.41, sub, ha="center", va="center", fontsize=12, color=S.GREY)
        if i < n - 1:
            fig.text(x + w + gap / 2, 0.515, "→", ha="center", va="center", fontsize=16, color=S.NAVY)
    if s > 2.4:
        fig.text(0.5, 0.25, "A photo is light turned into numbers, and numbers turned back into light.",
                 ha="center", fontsize=19, color=S.NAVY, fontweight="bold")

DRAW = {"light": sc_light, "filter": sc_filter, "bucket": sc_bucket, "adc": sc_adc, "mosaic": sc_mosaic,
        "split": sc_split, "fillg": lambda f, a, p: sc_fill(f, a, p * 0.5),
        "fillrb": lambda f, a, p: sc_fill(f, a, 0.5 + p * 0.5), "stack": sc_stack, "transfer": sc_transfer, "lights": sc_lights,
        "screen": sc_screen, "summary": sc_summary}

def frame(fig, t):
    fig.clf()
    i = int(np.searchsorted(STARTS, t, side="right") - 1); i = min(i, len(SCENES) - 1)
    p = (t - STARTS[i]) / SCENES[i][1]
    header(fig, i)
    watermark(fig)
    ax = canvas(fig)
    DRAW[SCENES[i][0]](fig, ax, p)

def contact_sheet(files, labels, name):
    """Numbered key frames, 3 per row, each with its scene line underneath."""
    from PIL import Image, ImageDraw, ImageFont
    W, H = 640, 360; cols = 3; rows = (len(files) + cols - 1) // cols; B = 44   # B = label band under each frame
    sheet = Image.new("RGB", (cols * W + (cols + 1) * 16, rows * (H + B) + (rows + 1) * 16), "white")
    font = ImageFont.truetype("DejaVuSans-Bold.ttf", 26); small = ImageFont.truetype("DejaVuSans.ttf", 17)
    d = ImageDraw.Draw(sheet)
    for i, fn in enumerate(files):
        im = Image.open(fn).convert("RGB").resize((W, H), Image.LANCZOS)
        x = 16 + (i % cols) * (W + 16); y = 16 + (i // cols) * (H + B + 16)
        sheet.paste(im, (x, y)); d.rectangle([x, y, x + W - 1, y + H - 1], outline=S.NAVY, width=2)
        d.rectangle([x, y + H + 4, x + 40, y + H + B - 2], fill=S.NAVY)
        d.text((x + 20, y + H + 4 + (B - 6) // 2), str(i + 1), fill="white", font=font, anchor="mm")
        d.text((x + 52, y + H + 4 + (B - 6) // 2), labels[i], fill=S.NAVY, font=small, anchor="lm")
    out = os.path.join(OUT, name); sheet.save(out); return out

KEYS = [sc[0] for sc in SCENES]
def at(key, frac): i = KEYS.index(key); return STARTS[i] + SCENES[i][1] * frac
def scene_of(t): return min(int(np.searchsorted(STARTS, t, side="right") - 1), len(SCENES) - 1)
def label(t):
    i = scene_of(t); return (f"Step {STEP_SCENES.index(SCENES[i]) + 1}: " if SCENES[i] in STEP_SCENES else "Recap") + SCENES[i][2]

def render(fig, times, folder):
    d = os.path.join(OUT, folder); os.makedirs(d, exist_ok=True)
    for old in os.listdir(d): os.remove(os.path.join(d, old))
    files = []
    for k, t in enumerate(times):
        frame(fig, t); fn = os.path.join(d, f"frame-{k + 1:02d}.png"); fig.savefig(fn, dpi=150); files.append(fn)
    return files

def numbers():
    """Every number shown on screen, recomputed from the photo, so the frames can be checked against it."""
    L = ["1-02 capture animation: numbers on screen (recomputed by make_capture_animation.py numbers)", ""]
    L.append("Step 3-4 bucket and ADC (full cell = 1.0 V, 8 bits): number = round(voltage / 1.0 V x 255)")
    for k in "RGB": L.append(f"  {k}: {LEVELS[k]:.2f} V -> {LEVELS[k]:.2f} x 255 = {LEVELS[k] * 255:.1f} -> {NUMS[k]}")
    L += ["", "Step 5-6 mosaic (6x6, RGGB): red cells %d, green %d, blue %d" % tuple(int((KIND == k).sum()) for k in "RGB"),
          "  mosaic values (real coffee photo, crop rows/cols 20-25 of the 48x48 patch):"]
    L += ["    " + " ".join(f"{v:3d}" for v in row) for row in MOS6]
    gv = [int(MOS6[q]) for q in G_NB]; rv = [int(MOS6[q]) for q in R_NB]
    L += ["", f"Step 7 green at red cell {G_T}: ({' + '.join(map(str, gv))}) / 4 = {sum(gv) / 4} -> {FULL['G'][G_T]}",
          f"Step 8 red at blue cell {R_T}: ({' + '.join(map(str, rv))}) / 4 = {sum(rv) / 4} -> {FULL['R'][R_T]}"]
    for k in "RGB":
        L += [f"  full {k} plane:"] + ["    " + " ".join(f"{v:3d}" for v in row) for row in FULL[k]]
    L += ["", f"Step 9 join: pixel at {G_T} = (R, G, B) = {PIX}",
          f"Step 10 cable sends {PIX[0]}, {PIX[1]}, {PIX[2]} in that order",
          f"Step 11 sub-pixels glow to {PIX[0]}, {PIX[1]}, {PIX[2]} (0 = off, 255 = fully on)",
          f"Checks: mean |filled 6x6 - real 6x6| = {np.abs(COLOR6 - TRUE6).mean():.1f} (< 20); "
          f"mean |filled photo - real photo| = {np.abs(FILLED - PATCH).mean():.3f} (< 0.05)"]
    out = os.path.join(OUT, "1-02-capture-animation-numbers.txt"); open(out, "w").write("\n".join(L) + "\n")
    print("\n".join(L)); return out

def check(fig):
    """Smallest text on screen at every half second. 24 px on a 1920-wide frame = 11.52 pt at 150 dpi."""
    worst = (99, None, None)
    for t in np.arange(0.05, TOTAL, 0.5):
        frame(fig, t)
        for txt in fig.findobj(lambda o: hasattr(o, "get_fontsize") and hasattr(o, "get_text")):
            if txt.get_text().strip() and txt.get_visible():
                fs = txt.get_fontsize()
                if fs < worst[0]: worst = (fs, t, txt.get_text()[:40])
    px = worst[0] * 150 / 72
    print(f"smallest text: {worst[0]} pt = {px:.1f} px at t = {worst[1]:.1f} s: {worst[2]!r}")
    assert px >= 24, "text smaller than 24 px"

def main(mode):
    fig = plt.figure(figsize=(12.8, 7.2), dpi=150)   # 1920x1080
    if mode == "storyboard":     # one key frame per scene (two for each fill step): the PDF key-frame strip
        picks = [at(k, 0.97) for k in KEYS]
        picks.insert(KEYS.index("fillrb") + 1, at("fillrb", 0.6))
        files = render(fig, picks, "anim-storyboard")
        print(contact_sheet(files, [label(t) for t in picks], "1-02-capture-animation-storyboard.png"))
    elif mode == "contact":      # 6 frames for a quick review (SOP)
        picks = [at("filter", 0.97), at("adc", 0.97), at("fillg", 0.97), at("stack", 0.97), at("lights", 0.97),
                 at("summary", 0.97)]
        files = render(fig, picks, "anim-contact")
        print(contact_sheet(files, [label(t) for t in picks], "1-02-capture-animation-contact-sheet.png"))
    elif mode == "numbers":
        numbers()
    elif mode == "check":
        check(fig)
    else:
        tmp = "/tmp/capture_frames"; shutil.rmtree(tmp, ignore_errors=True); os.makedirs(tmp)
        n = int(TOTAL * FPS)              # the summary scene is the last 5 s
        for k in range(n):
            frame(fig, min(k / FPS, TOTAL - 1e-3)); fig.savefig(f"{tmp}/f{k:05d}.png", dpi=150)
        out = os.path.join(OUT, "1-02-capture-animation.mp4")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{tmp}/f%05d.png",
                        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "20", out], check=True)
        print(out, f"{n / FPS:.1f} s")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "storyboard")
