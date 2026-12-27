"""Render the captioned explainer video.

Run:  python video/make_video.py [--preview] [--music PATH]
Needs Pillow, ffmpeg and the Windows fonts named below. Writes beside this file:
  explainer_silent.mp4          no sound; kept in git
  captions.srt                  the full script
  out/explainer_with_music.mp4  only if --music is given; ignored by git, because the song is not ours to share Every number shown is read from checks/results.json or derived
in limits() below.
"""
import argparse, json, math, subprocess, sys
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
W, H, FPS = 1920, 1080, 30
FONTS = Path("C:/Windows/Fonts")
BG, BAND, CHALK, DIM = "#17403C", "#0A1F1D", "#F4F1E8", "#9FBDB6"
GOLD, RED, INK = "#F2B63C", "#C73E2E", "#2A2118"
PAPERS = ["#DDB886", "#E9E0C9", "#A9C3CF", "#B9CBA0", "#E0AFA0"]


def limits():
    """Limits on the label ratio, 1/(b(1-at)) with b = 1/2 (paper, Table 1), checked against results.json."""
    a = F(1, 2) + F(1, 2) * F(1, 10)
    rows = [("Hard to pass on", 1 / (F(1, 2) * (1 - F(1, 2)))),
            ("A god who keeps quiet", 1 / (F(1, 2) * (1 - a))),
            ("Both together", 1 / (F(1, 2) * (1 - a / 2)))]
    saved = json.loads((HERE.parent / "checks" / "results.json").read_text(encoding="utf-8"))["checks"]["P1g_transmission_and_reticence"]
    for (_, v), key in zip(rows, ("transmission_only", "reticence_only", "both")):
        assert F(saved[key + "_ratio_max"].split()[0]) == v, key
    return rows


# (scene, seconds, caption). Captions are the script: plain words, at most two lines.
SCRIPT = [
    ("title", 6.0, ""),
    ("wager", 5.0, "Blaise Pascal asked: what should you do if you can't tell whether God exists?"),
    ("wager", 5.5, "His advice: bet on God. The cost is small, and the prize could last for ever."),
    ("many", 5.5, "But picture a row of sealed envelopes. Each one says: choose me and be rewarded."),
    ("many", 4.5, "They can't all be right, and you can't look inside."),
    ("missing", 5.5, "Now notice what is missing. No envelope says: choose none, and be rewarded."),
    ("missing", 5.0, "Some defenders of the bet reply: nobody teaches that, so ignore it."),
    ("missing", 4.0, "This paper asks: how good is that reason?"),
    ("voice", 5.5, "Question one: voice. Would these promises be here even if they were false?"),
    ("voice", 5.5, "If only one can be true, the others are false. Yet there they are."),
    ("voice", 4.5, "So a promise, by itself, is limited evidence that it is true."),
    ("silence", 5.5, "Question two: silence. If the missing promise were true, would we have heard it?"),
    ("need", 6.0, "To join a religion, you must first hear of it. To stay out, you don't need to hear a thing."),
    ("chain", 6.5, "And \u201cjoin us\u201d is easy to hand down. \u201cStay out\u201d has few people to carry it."),
    ("coin", 5.0, "Suppose a true message had only an even chance of reaching us."),
    ("double", 6.0, "Then hearing nothing can, at most, double the odds against it. It can't rule it out."),
    ("bars", 6.5, "Put both clues together, and in the paper's three examples the limit is about 3 to 4 times."),
    ("bars", 3.5, "These are examples, not measurements."),
    ("prize", 6.5, "Can a bigger prize settle it? No. If both prizes grow alike, the better bet stays the same."),
    ("scale", 5.5, "So the silence may count for something. But it is weaker than it looks."),
    ("scale", 6.0, "The paper does not say that faith is foolish. Good reasons for it still count."),
    ("who", 4.5, "But the size of the prize is not enough."),
    ("who", 5.0, "You also have to ask who wrote the envelopes."),
    ("end", 9.0, ""),
]


@lru_cache(None)
def font(name, size):
    return ImageFont.truetype(str(FONTS / name), size)


HEAD, BODY, SEMI, HAND = "constanb.ttf", "segoeui.ttf", "seguisb.ttf", "segoeprb.ttf"


def ease(x):
    x = min(1, max(0, x))
    return 1 - (1 - x) ** 3


def ramp(t, start, dur=0.6):
    return ease((t - start) / dur)


def wrap(text, f, width):
    lines, cur = [], ""
    for w in text.split():
        trial = (cur + " " + w).strip()
        if f.getlength(trial) <= width or not cur:
            cur = trial
        else:
            lines.append(cur); cur = w
    return lines + [cur]


def balanced(text, f, width):
    """Wrap to the fewest lines, then narrow so the lines are even."""
    best = wrap(text, f, width)
    for w in range(int(width), 40, -10):
        trial = wrap(text, f, w)
        if len(trial) > len(best):
            break
        best = trial
    return best


@lru_cache(512)
def label(text, fname, size, color, width=9999):
    text = text.replace("'", "\u2019")
    f = font(fname, size)
    lines = balanced(text, f, width) if f.getlength(text) > width else [text]
    lh = int(size * 1.32)
    im = Image.new("RGBA", (int(max(f.getlength(l) for l in lines)) + 12, lh * len(lines) + 8), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        d.text((im.width / 2, i * lh + lh / 2 + 2), l, font=f, fill=color, anchor="mm")
    return im


@lru_cache(256)
def shape(kind, w, h, color, extra=None):
    """Anti-aliased sprite, drawn at 4x and reduced."""
    k = 4
    im = Image.new("RGBA", (w * k, h * k), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x, y = w * k - 1, h * k - 1
    if kind == "envelope":
        d.rounded_rectangle((0, 0, x, y), 10 * k, fill=color)
        dark = tuple(int(c * .82) for c in Image.new("RGB", (1, 1), color).getpixel((0, 0)))
        d.line((6 * k, 5 * k, x / 2, y * .43, x - 6 * k, 5 * k), fill=dark, width=4 * k, joint="curve")
        r = h * k * .085
        d.ellipse((x / 2 - r, y * .43 - r, x / 2 + r, y * .43 + r), fill=RED)
    elif kind == "ghost":
        for i in range(0, w * k, 26 * k):
            for yy in (2 * k, y - 2 * k):
                d.line((i, yy, min(i + 15 * k, x), yy), fill=color, width=4 * k)
        for i in range(0, h * k, 26 * k):
            for xx in (2 * k, x - 2 * k):
                d.line((xx, i, xx, min(i + 15 * k, y)), fill=color, width=4 * k)
    elif kind == "person":
        r = w * k * .27
        d.ellipse((x / 2 - r, 0, x / 2 + r, 2 * r), fill=color)
        d.rounded_rectangle((x * .08, 2.25 * r, x * .92, y * 1.4), w * k * .38, fill=color)
    elif kind == "disc":
        d.ellipse((0, 0, x, y), fill=color)
    elif kind == "box":
        d.rounded_rectangle((0, 0, x, y), min(8 * k, x / 2, y / 2), fill=color)
    elif kind == "frame":
        d.rounded_rectangle((2 * k, 2 * k, x - 2 * k, y - 2 * k), 14 * k, outline=color, width=6 * k)
    elif kind == "arrow":
        m = y / 2
        d.line((0, m, x - m, m), fill=color, width=int(6 * k))
        d.polygon([(x, m), (x - 1.5 * m, 0), (x - 1.5 * m, y)], fill=color)
    elif kind == "beam":
        d.rounded_rectangle((0, y / 2 - 6 * k, x, y / 2 + 6 * k), 6 * k, fill=color)
    return im.resize((w, h), Image.LANCZOS)


@lru_cache(256)
def envelope(i, w, text=None):
    h = int(w * .66)
    im = shape("envelope", w, h, PAPERS[i % 5]).copy()
    if text:
        t = label(text, HAND, int(w * (.15 if len(text) < 11 else .092)), INK, w * .88)
        im.alpha_composite(t, ((w - t.width) // 2, int(h * .755 - t.height / 2)))
    return im


@lru_cache(64)
def ghost(w, text=None, color=CHALK):
    h = int(w * .66)
    im = shape("ghost", w, h, color).copy()
    if text:
        t = label(text, HAND, int(w * .092), color, w * .84)
        im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
    return im


def put(c, im, cx, cy, a=1.0):
    """Paste sprite centred on (cx, cy) with opacity a."""
    if a <= .004:
        return
    if a < 1:
        im = im.copy()
        im.putalpha(im.getchannel("A").point(lambda v: int(v * a)))
    c.paste(im, (round(cx - im.width / 2), round(cy - im.height / 2)), im)


def text(c, s, cx, cy, size=40, color=CHALK, f=SEMI, a=1.0, width=9999):
    put(c, label(s, f, size, color, width), cx, cy, a)


PROMISE = "Choose me and be rewarded"
XS = [240 + 360 * i for i in range(5)]


def row(c, y, w, a=1.0, alphas=None, xs=XS, words=PROMISE):
    for i, x in enumerate(xs):
        put(c, envelope(i, w, words), x, y, a * (alphas[i] if alphas else 1))


# Each scene draws the stage (y 0-840). t: seconds into the scene; b: start times of its captions.
def s_title(c, t, b):
    for i in range(5):
        k = ramp(t, .2 + i * .15, .9)
        put(c, envelope(i, 270), 380 + i * 290, 1010 - 790 * k + 46 * abs(i - 2), k)
    a = ramp(t, 1.3, .8)
    text(c, "Who Writes the Envelopes?", 960, 560, 112, f=HEAD, a=a)
    text(c, "Pascal\u2019s Wager, explained in simple words", 960, 680, 50, DIM, BODY, ramp(t, 2.0, .8))


def s_wager(c, t, b):
    cols, rows = [860, 1360], [330, 600]
    for x, s in zip(cols, ("God exists", "No God")):
        text(c, s, x, 160, 48, a=ramp(t, .3))
    for y, s in zip(rows, ("Take up religion", "Don\u2019t")):
        text(c, s, 380, y, 48, a=ramp(t, .7))
    cells = [("Endless reward", GOLD, INK), ("Small cost", "#2B5C56", CHALK), ("No reward", "#2B5C56", CHALK), ("Small gain", "#2B5C56", CHALK)]
    for i, (s, col, ink) in enumerate(cells):
        a = ramp(t, 1.2 + .35 * i)
        x, y = cols[i % 2], rows[i // 2]
        put(c, shape("box", 460, 230, col), x, y, a)
        text(c, s, x, y, 50, ink, a=a)
    put(c, shape("frame", 492, 262, CHALK), cols[0], rows[0], ramp(t, b[1] + .3))


def s_many(c, t, b):
    for i, x in enumerate(XS):
        k = ramp(t, .2 + .25 * i, .7)
        put(c, envelope(i, 320, PROMISE), x, 1000 - 560 * k, k)
        text(c, "?", x, 210, 130, GOLD, HEAD, ramp(t, b[1] + .2 + .12 * i))


def s_missing(c, t, b):
    row(c, 190, 300, ramp(t, 0, .5))
    k = ramp(t, .8, .8)
    put(c, ghost(480, "Choose none and be rewarded"), 960, 530, k * (1 - .6 * ramp(t, b[1] + .5) + .6 * ramp(t, b[2] + .2)))
    a = ramp(t, b[1] + .6) * (1 - ramp(t, b[2], .4))
    put(c, shape("box", 300, 84, RED), 960, 770, a)
    text(c, "Ignore it?", 960, 768, 46, a=a)
    text(c, "?", 1300, 530, 220, GOLD, HEAD, ramp(t, b[2] + .4))


def heading(c, t, n, s):
    text(c, f"{n}. {s}", 960, 120, 92, f=HEAD, a=ramp(t, .1))


def s_voice(c, t, b):
    heading(c, t, 1, "Voice")
    if t < b[1]:
        row(c, 460, 320, ramp(t, .4))
        text(c, "Would we see these anyway?", 960, 700, 48, DIM, a=ramp(t, 1.4))
    elif t < b[2]:
        n = int((t - b[1]) / 1.05) % 5
        row(c, 460, 320, alphas=[1 if i == n else .32 for i in range(5)])
        put(c, shape("frame", 350, 241, GOLD), XS[n], 460)
        text(c, "At most one can be true", 960, 700, 48, DIM, a=ramp(t, b[1] + .3))
    else:
        row(c, 460, 320, alphas=[.32 + .68 * ramp(t, b[2])] * 5)
        text(c, "Promises turn up, true or not", 960, 700, 48, DIM, a=ramp(t, b[2] + .3))


def s_silence(c, t, b):
    heading(c, t, 2, "Silence")
    put(c, ghost(560, "Choose none and be rewarded"), 960, 480, ramp(t, .5))
    text(c, "Not true?   Or true, but never heard?", 960, 750, 48, DIM, a=ramp(t, 2.0))


def s_need(c, t, b):
    for x, s in ((500, "To join"), (1420, "To stay out")):
        text(c, s, x, 150, 68, f=HEAD, a=ramp(t, .2))
        put(c, shape("person", 210, 260, CHALK), x + (170 if x < 960 else 0), 480, ramp(t, .4))
    put(c, shape("box", 4, 600, "#3A6A64"), 960, 430)
    k = ramp(t, 1.0, 1.4)
    put(c, envelope(0, 250, "Join us"), 130 + 230 * k, 480, k)
    text(c, "The message must reach you", 500, 730, 44, DIM, a=ramp(t, 1.8))
    text(c, "No message needed", 1420, 730, 44, DIM, a=ramp(t, 3.2))


def s_chain(c, t, b):
    xs = [330 + 250 * i for i in range(6)]
    for i, x in enumerate(xs):
        put(c, shape("person", 120, 150, CHALK), x, 270, ramp(t, .1 + .08 * i))
        put(c, shape("person", 120, 150, CHALK), x, 670, ramp(t, .1 + .08 * i) * (1 if i == 0 else .22))
    k = min(1, max(0, (t - .9) / 2.6))
    put(c, envelope(3, 170, "Join us"), xs[0] + (xs[-1] - xs[0]) * k, 120 - 22 * abs(math.sin(k * 5 * math.pi)), ramp(t, .6))
    j = ramp(t, 3.5, 1.3)
    stall = ramp(t, 4.7, 1.0)
    put(c, envelope(4, 170, "Stay out"), xs[0] + 250 * j, 520, ramp(t, 3.1) * (1 - .6 * stall))
    text(c, "Reaches you", 1580, 385, 40, GOLD, a=ramp(t, 3.4))
    text(c, "Rarely gets this far", 1540, 790, 40, DIM, a=ramp(t, 5.2))


def s_coin(c, t, b):
    a, d = ramp(t, .4), ramp(t, 1.2)
    put(c, envelope(1, 470, "Choose none and be rewarded"), 560, 400, a)
    text(c, "Half the time it reaches us", 560, 650, 46, a=a)
    put(c, ghost(470), 1360, 400, d)
    text(c, "Half the time it doesn\u2019t", 1360, 650, 46, a=d)


def bar(c, x, base, w, h, col, a=1):
    if h >= 2:
        put(c, shape("box", w, int(h), col), x, base - h / 2, a)


def s_double(c, t, b):
    text(c, "Say both start with equal odds", 960, 110, 46, DIM, a=ramp(t, .2))
    k = ramp(t, 1.8, 1.2)
    bar(c, 660, 690, 260, 210 * ramp(t, .4) + 210 * k, GOLD)
    bar(c, 1260, 690, 260, 210 * ramp(t, .4), CHALK)
    text(c, "A religion", 660, 740, 46, a=ramp(t, .4))
    text(c, "The missing promise", 1260, 740, 46, a=ramp(t, .4))
    text(c, "2 at most" if k > .5 else "1", 660, 640 - 210 - 210 * k + 10, 58, GOLD, a=ramp(t, .8))
    text(c, "1", 1260, 440, 58, a=ramp(t, .8))
    text(c, "Still there", 1260, 580, 44, INK, a=ramp(t, 3.2))


def s_bars(c, t, b):
    text(c, "The most both clues can multiply the odds", 960, 120, 50, a=ramp(t, .1))
    for i, (s, v) in enumerate(limits()):
        y, k = 310 + 185 * i, ramp(t, .5 + .5 * i, 1)
        put(c, label(s, SEMI, 46, CHALK), 640 - label(s, SEMI, 46, CHALK).width / 2, y, k)
        w = int(210 * float(v) * k)
        if w > 4:
            put(c, shape("box", w, 96, GOLD if i < 2 else CHALK), 690 + w / 2, y)
            text(c, f"{float(v):.1f}\u00d7".replace(".0", ""), 690 + w + 85, y, 54, a=k)


def s_prize(c, t, b):
    step = 0 if t < 2.2 else 1 if t < 3.8 else 2
    p = [0, 2.2, 3.8][step]
    sizes = [90, 180, 300]
    prev = sizes[max(0, step - 1)]
    s = int(prev + (sizes[step] - prev) * ramp(t, p, .7)) // 2 * 2
    for x, name, ch in ((620, "Bet A", 330), (1300, "Bet B", 220)):
        a = ramp(t, .2)
        text(c, name, x, 90, 60, f=HEAD, a=a)
        put(c, shape("disc", s, s, GOLD), x, 310, a)
        text(c, "Prize", x, 310, 28 + step * 14, INK, a=a)
        put(c, shape("box", 400, 44, "#2B5C56"), x, 560, a)
        put(c, shape("box", ch, 44, CHALK), x - 200 + ch / 2, 560, a)
        text(c, "Chance of being right", x, 625, 38, DIM, a=a)
    a = ramp(t, 1.0)
    put(c, shape("box", 330, 88, RED), 620, 745, a)
    text(c, "Better bet", 620, 743, 48, a=a)


def s_scale(c, t, b):
    k2 = ramp(t, b[1] + 2.6, 1.0)
    ang = 3.5 * ramp(t, 1.2, 1.0) + 7 * k2
    a = ramp(t, .1)
    put(c, shape("box", 18, 440, DIM), 960, 490, a)
    put(c, shape("box", 320, 26, DIM), 960, 715, a)
    put(c, shape("beam", 1000, 24, CHALK).rotate(ang, Image.BICUBIC, expand=True), 960, 280, a)
    dx, dy = 490 * math.cos(math.radians(ang)), 490 * math.sin(math.radians(ang))
    for sgn in (-1, 1):
        x, y = 960 + sgn * dx, 280 - sgn * dy
        put(c, shape("box", 6, 190, DIM), x, y + 95, a)
        put(c, shape("box", 380, 16, CHALK), x, y + 195, a)
    x, y = 960 - dx, 280 + dy
    put(c, shape("box", 200, 58, GOLD), x, y + 157, ramp(t, .8))
    text(c, "Silence", x, y + 155, 36, INK, a=ramp(t, .8))
    put(c, shape("box", 330, 96, CHALK), x, y + 78, k2)
    text(c, "Good reasons", x, y + 76, 42, INK, a=k2)
    text(c, "For a religion", 470, 790, 42, DIM, a=a)
    text(c, "For the missing promise", 1450, 790, 42, DIM, a=a)


def s_who(c, t, b):
    xs = [180 + 312 * i for i in range(6)]
    asked = t >= b[1]
    for i, x in enumerate(xs):
        a = ramp(t, .1 + .08 * i)
        flip = ramp(t, b[1] + .1 + .15 * i, .5) if asked else 0
        s = "Who wrote this?" if flip > .5 else PROMISE
        g = "Would anyone write this?" if flip > .5 else "Choose none and be rewarded"
        im = envelope(i, 290, s) if i < 5 else ghost(290, g)
        squash = abs(1 - 2 * flip) if 0 < flip < 1 else 1
        if squash < 1:
            im = im.resize((im.width, max(2, int(im.height * squash))))
        put(c, im, x, 430, a)


def s_end(c, t, b):
    text(c, "Who Writes the Envelopes?", 960, 200, 96, f=HEAD, a=ramp(t, .2))
    text(c, "Pascal\u2019s Wager and the Evidence of Silence", 960, 310, 52, DIM, BODY, ramp(t, .5))
    text(c, "Read the paper, the proofs and the checks:", 960, 480, 42, a=ramp(t, .9))
    text(c, "github.com/batestguy/pascals-wager-paper", 960, 550, 50, GOLD, a=ramp(t, .9))
    text(c, "Submitted to a journal. Not yet peer reviewed.", 960, 720, 38, DIM, BODY, ramp(t, 1.4))
    text(c, "Paper and video were made with substantial help from AI (Claude).", 960, 785, 38, DIM, BODY, ramp(t, 1.4))


def timeline():
    """Scene spans: (name, start, end, caption start times within the scene); and caption spans."""
    spans, caps, t = [], [], 0.0
    for name, dur, cap in SCRIPT:
        if spans and spans[-1][0] == name:
            spans[-1][3].append(t - spans[-1][1]); spans[-1][2] = t + dur
        else:
            spans.append([name, t, t + dur, [0.0]])
        if cap:
            caps.append((t, t + dur, cap))
        t += dur
    return spans, caps, t


SPANS, CAPS, TOTAL = timeline()


def frame(n, music=None):
    t = n / FPS
    name, a, z, b = next((s for s in SPANS if s[1] <= t < s[2]), SPANS[-1])
    c = Image.new("RGB", (W, H), BG)
    globals()["s_" + name](c, t - a, b)
    fade = min(1, (t - a) / .3 + .02, (z - t) / .3) if name != "end" else min(1, (t - a) / .3 + .02)
    if fade < 1:
        c = Image.blend(Image.new("RGB", (W, H), BG), c, max(0, fade))
    cap = next((x for x in CAPS if x[0] <= t < x[1]), None)
    if cap:
        ImageDraw.Draw(c).rectangle((0, 850, W, H), fill=BAND)
        put(c, label(cap[2], SEMI, 56, "#FFFFFF", 1640), 960, 965, min(1, (t - cap[0]) / .2 + .05))
    if music and name == "end":
        text(c, music, 960, 900, 34, DIM, BODY, ramp(t - a, 1.4))
    if t > TOTAL - .8:
        c = Image.blend(c, Image.new("RGB", (W, H), "black"), min(1, (t - TOTAL + .8) / .75))
    return c


def render(job):
    path, first, last, music = job
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                          "-i", "-", "-c:v", "libx264", "-preset", "slow", "-crf", "21", "-tune", "animation", "-pix_fmt", "yuv420p", path],
                         stdin=subprocess.PIPE)
    for n in range(first, last):
        p.stdin.write(frame(n, music).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(path)
    return path


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02}:{ms // 60000 % 60:02}:{ms // 1000 % 60:02},{ms % 1000:03}"


def concat(parts, out):
    lst = OUT / "parts.txt"
    lst.write_text("".join(f"file '{Path(p).name}'\n" for p in parts), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", str(lst), "-c", "copy", "-movflags", "+faststart", str(out)], check=True)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--preview", action="store_true", help="write a contact sheet only")
    ap.add_argument("--music"); ap.add_argument("--credit", help="music credit for the end card")
    ap.add_argument("--workers", type=int, default=3)
    o = ap.parse_args()
    OUT.mkdir(exist_ok=True)
    limits()
    for a, z, s in CAPS:
        assert len(s) / (z - a) <= 17, f"too fast to read: {s}"
        assert len(balanced(s, font(SEMI, 56), 1640)) <= 2, f"over two lines: {s}"
    (HERE / "captions.srt").write_text("".join(f"{i}\n{stamp(a)} --> {stamp(z)}\n{s}\n\n" for i, (a, z, s) in enumerate(CAPS, 1)), encoding="utf-8")
    print(f"{TOTAL:.1f} s, {len(CAPS)} captions")
    if o.preview:
        t, picks = 0, []
        for _, d, _ in SCRIPT:
            picks.append(t + d - .45); t += d
        picks[-1] = TOTAL - 1.5
        for k in range(0, len(picks), 8):
            sheet = Image.new("RGB", (1920, 2160))
            for j, p in enumerate(picks[k:k + 8]):
                sheet.paste(frame(int(p * FPS), o.credit).resize((956, 538)), (j % 2 * 960, j // 2 * 540))
            sheet.save(OUT / f"sheet{k // 8}.png")
        return
    total, end = round(TOTAL * FPS), round(SPANS[-1][1] * FPS)
    cuts = [round(end * i / o.workers) for i in range(o.workers + 1)]
    jobs = [(str(OUT / f"part{i}.mp4"), cuts[i], cuts[i + 1], None) for i in range(o.workers)]
    jobs.append((str(OUT / "end_silent.mp4"), end, total, None))
    if o.music:
        jobs.append((str(OUT / "end_music.mp4"), end, total, o.credit))
    with ProcessPoolExecutor(o.workers) as ex:
        done = list(ex.map(render, jobs))
    body = done[:o.workers]
    concat(body + [done[o.workers]], HERE / "explainer_silent.mp4")
    if o.music:
        concat(body + [done[o.workers + 1]], OUT / "picture.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(OUT / "picture.mp4"), "-i", o.music, "-map", "0:v", "-map", "1:a", "-t", f"{TOTAL:.3f}",
                        "-af", f"volume=-11dB,afade=t=in:d=1,afade=t=out:st={TOTAL - 5:.2f}:d=5", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                        "-movflags", "+faststart", str(OUT / "explainer_with_music.mp4")], check=True)
        (OUT / "picture.mp4").unlink()
    for p in done + [OUT / "parts.txt"]:
        Path(p).unlink()


if __name__ == "__main__":
    main()
