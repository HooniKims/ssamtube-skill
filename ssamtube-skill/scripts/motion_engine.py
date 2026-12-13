# -*- coding: utf-8 -*-
"""작은 모션 그래픽 엔진: PIL로 프레임을 그려 ffmpeg에 넘긴다.

환경 변수
  FONT_DIR  Pretendard otf 폴더(필수). 예: package/dist/public/static
  FPS       기본 60
  CRF       기본 17

쓰는 법(예)
  from motion_engine import *
  v = Video("s01.mp4")
  def frame(fr, t):
      fr.appear(T("GPT-6.3 Astra", "Black", 120, GREEN), 160, 400, t, 0.2)
  v.scene(frame, 5.0, Image.new("RGB", (W, H), CREAM)); v.close()
"""
import os, math, subprocess, functools
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import numpy as np

W, H = 1920, 1080
FPS = int(os.environ.get("FPS", "60"))
FD = os.environ.get("FONT_DIR", os.path.join(os.path.dirname(os.path.abspath(__file__)), "fonts"))
CREAM = (246, 236, 221); GREEN = (31, 92, 74); INK = (31, 42, 40); YEL = (247, 210, 74)
RED = (217, 72, 43); NAVY = (16, 37, 92); WHITE = (255, 255, 255); GRAY = (112, 120, 116)
PAPER = (251, 250, 247); LINE = (223, 219, 210); BLUEB = (228, 238, 255); SOFTG = (226, 240, 233)


@functools.lru_cache(None)
def F(w, s):
    return ImageFont.truetype(f"{FD}/Pretendard-{w}.otf", s)


def ease(p):
    p = max(0.0, min(1.0, p))
    return 1 - (1 - p) ** 3


def ease_io(p):
    p = max(0.0, min(1.0, p))
    return p * p * (3 - 2 * p)


@functools.lru_cache(None)
def T(text, w="Bold", s=40, fill=INK):
    """글자 이미지(RGBA). 높이는 글꼴의 줄 높이로 고정."""
    f = F(w, s)
    asc, desc = f.getmetrics()
    wd = int(math.ceil(f.getlength(text))) + 4
    im = Image.new("RGBA", (wd, asc + desc + 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((2, 2), text, font=f, fill=fill + (255,))
    return im


def tw(text, w, s):
    return F(w, s).getlength(text)


def wrap(text, w, s, maxw):
    words, lines, cur = text.split(" "), [], ""
    for wd in words:
        t = (cur + " " + wd).strip()
        if tw(t, w, s) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur); cur = wd
    if cur:
        lines.append(cur)
    return lines


@functools.lru_cache(None)
def TB(text, w="Medium", s=36, fill=INK, maxw=800, lh=1.4, align="left"):
    """여러 줄 글자 이미지."""
    lines = wrap(text, w, s, maxw)
    f = F(w, s)
    asc, desc = f.getmetrics()
    step = int(s * lh)
    wd = int(max(f.getlength(l) for l in lines)) + 4
    im = Image.new("RGBA", (wd, step * (len(lines) - 1) + asc + desc + 4), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lines):
        x = 2 if align == "left" else (wd - f.getlength(l)) / 2
        d.text((x, 2 + i * step), l, font=f, fill=fill + (255,))
    return im


@functools.lru_cache(None)
def box(w, h, r=24, fill=WHITE, outline=None, ow=0, shadow=0, dash=False):
    """둥근 사각형. shadow>0이면 그림자 여백(shadow*2)이 이미지에 포함된다."""
    pad = shadow * 2
    im = Image.new("RGBA", (w + pad * 2, h + pad * 2), (0, 0, 0, 0))
    if shadow:
        sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).rounded_rectangle((pad, pad + shadow // 2, pad + w, pad + h + shadow // 2), r, fill=(20, 30, 28, 70))
        im = sh.filter(ImageFilter.GaussianBlur(shadow * 0.7))
    S = 2
    big = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(big)
    f = None if fill is None else (fill + (255,) if len(fill) == 3 else fill)
    if dash:
        d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), r * S, fill=f)
        # 점선 테두리
        per = 2 * (w + h) * S
        seg = 36
        o = outline + (255,)
        for x in range(r * S, (w - r) * S, seg * 2):
            d.line((x, ow, min(x + seg, (w - r) * S), ow), fill=o, width=ow * S)
            d.line((x, h * S - ow - 1, min(x + seg, (w - r) * S), h * S - ow - 1), fill=o, width=ow * S)
        for y in range(r * S, (h - r) * S, seg * 2):
            d.line((ow, y, ow, min(y + seg, (h - r) * S)), fill=o, width=ow * S)
            d.line((w * S - ow - 1, y, w * S - ow - 1, min(y + seg, (h - r) * S)), fill=o, width=ow * S)
    else:
        d.rounded_rectangle((0, 0, w * S - 1, h * S - 1), r * S, fill=f,
                            outline=None if outline is None else outline + (255,), width=ow * S)
    small = big.resize((w, h), Image.LANCZOS)
    im.alpha_composite(small, (pad, pad))
    return im


@functools.lru_cache(None)
def pill(text, w="Bold", s=32, fg=WHITE, bg=GREEN, px=26, py=12):
    t = T(text, w, s, fg)
    b = box(t.width + px * 2, t.height + py * 2, (t.height + py * 2) // 2, bg).copy()
    b.alpha_composite(t, (px, py))
    return b


@functools.lru_cache(None)
def numchip(n, size=64, bg=YEL, fg=INK, round_=False):
    b = box(size, size, size // 2 if round_ else 14, bg).copy()
    t = T(str(n), "Black", int(size * 0.62), fg)
    b.alpha_composite(t, ((size - t.width) // 2, (size - t.height) // 2 - 1))
    return b


@functools.lru_cache(None)
def check(size=56, bg=GREEN):
    S = 3
    im = Image.new("RGBA", (size * S, size * S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((0, 0, size * S - 1, size * S - 1), fill=bg + (255,))
    pts = [(0.26, 0.52), (0.44, 0.70), (0.76, 0.34)]
    d.line([(x * size * S, y * size * S) for x, y in pts], fill=(255, 255, 255, 255), width=int(size * S * 0.11), joint="curve")
    return im.resize((size, size), Image.LANCZOS)


class Fr:
    """한 프레임. dry=True면 그리지 않고 서명(sig)만 모은다."""

    def __init__(self, bg, dry):
        self.dry = dry
        self.sig = []
        self.im = None if dry else bg.copy()

    def put(self, img, x, y, a=1.0, key=None):
        a = max(0.0, min(1.0, a))
        if a <= 0.004:
            return
        self.sig.append((key if key is not None else id(img), int(round(x)), int(round(y)), int(a * 50)))
        if self.dry:
            return
        if callable(img):
            img = img()
        if a >= 0.99:
            self.im.paste(img, (int(round(x)), int(round(y))), img)
        else:
            m = img.getchannel("A").point(lambda v: int(v * a))
            self.im.paste(img, (int(round(x)), int(round(y))), m)

    def appear(self, img, x, y, t, t0, kind="up", dur=0.45, dist=36, t1=None, key=None):
        """t0에 나타나고(선택) t1에 사라진다."""
        if t < t0:
            return
        p = ease((t - t0) / dur)
        a = p
        if t1 is not None:
            if t > t1 + 0.3:
                return
            if t > t1:
                a = a * (1 - (t - t1) / 0.3)
        dx = dy = 0
        if kind == "up":
            dy = (1 - p) * dist
        elif kind == "down":
            dy = -(1 - p) * dist
        elif kind == "left":
            dx = -(1 - p) * dist
        elif kind == "right":
            dx = (1 - p) * dist
        self.put(img, x + dx, y + dy, a, key)

    def wipe(self, img, x, y, t, t0, dur=0.6):
        """왼쪽에서 오른쪽으로 그어지는 형광펜."""
        if t < t0:
            return
        p = ease((t - t0) / dur)
        wpx = max(1, int(img.width * p))
        self.put(lambda: img.crop((0, 0, wpx, img.height)), x, y, 1.0, key=("wipe", id(img), wpx))


def hl(w, h=34, color=YEL):
    return box(int(w), h, 8, color)


def countup(t, t0, dur, target, dec=0):
    p = ease((t - t0) / dur)
    v = target * p
    return f"{v:.{dec}f}"


class Video:
    """장면 함수들을 차례로 그려 mp4로 쓴다."""

    def __init__(self, path, crf=None):
        crf = crf if crf is not None else int(os.environ.get("CRF", "17"))
        pix = os.environ.get("PIX", "yuv420p")
        self.p = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
             "-i", "-", "-vf", f"scale=out_color_matrix=bt709:out_range=tv,format={pix}", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", str(crf), "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", path],
            stdin=subprocess.PIPE)

    def scene(self, fn, dur, bg):
        n = int(round(dur * FPS))
        last_sig, last_bytes, drawn = None, None, 0
        for i in range(n):
            t = i / FPS
            f = Fr(bg, True)
            fn(f, t)
            if f.sig != last_sig:
                g = Fr(bg, False)
                fn(g, t)
                last_bytes = g.im.convert("RGB").tobytes()
                last_sig = f.sig
                drawn += 1
            self.p.stdin.write(last_bytes)
        return n, drawn

    def close(self):
        self.p.stdin.close()
        self.p.wait()
