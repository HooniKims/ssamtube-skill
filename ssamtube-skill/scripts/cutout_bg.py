#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""단색에 가까운 배경을 지워 투명 PNG로 만든다(캐릭터 그림용).

  python3 cutout_bg.py <원본 그림> <출력.png> [미리보기.png] [--tol 38] [--min-hole 150] [--hole-tol 18]

- 네 모서리와 가장자리에서 배경색을 읽는다.
- 가장자리에서 이어진 배경을 지우고, 캐릭터 안쪽에 갇힌 배경(헤드폰 밴드 안쪽 등)도
  크기가 --min-hole 픽셀보다 크고 색이 배경과 아주 가까울 때(--hole-tol)만 지운다.
- 미리보기는 남색, 체크무늬, 크림색 위에 올린 그림이다. 가장자리를 눈으로 확인한다.
필요한 것: Pillow, numpy
"""
import argparse
import numpy as np
from PIL import Image, ImageDraw, ImageFilter


def border_color(a):
    h, w, _ = a.shape
    k = max(4, min(h, w) // 40)
    edge = np.concatenate([a[:k].reshape(-1, 3), a[-k:].reshape(-1, 3), a[:, :k].reshape(-1, 3), a[:, -k:].reshape(-1, 3)])
    return np.median(edge, axis=0)


def components(mask):
    """mask(True)의 연결 요소에 번호를 붙인다(4방향)."""
    from collections import deque
    h, w = mask.shape
    lab = np.zeros((h, w), np.int32); n = 0
    for y in range(h):
        for x in range(w):
            if mask[y, x] and lab[y, x] == 0:
                n += 1; q = deque([(y, x)]); lab[y, x] = n
                while q:
                    cy, cx = q.popleft()
                    for ny, nx in ((cy + 1, cx), (cy - 1, cx), (cy, cx + 1), (cy, cx - 1)):
                        if 0 <= ny < h and 0 <= nx < w and mask[ny, nx] and lab[ny, nx] == 0:
                            lab[ny, nx] = n; q.append((ny, nx))
    return lab, n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("src"); ap.add_argument("out"); ap.add_argument("preview", nargs="?")
    ap.add_argument("--tol", type=float, default=38, help="배경색과의 색 거리 허용값(0~441)")
    ap.add_argument("--min-hole", type=int, default=150, help="안쪽 배경으로 지울 최소 크기(픽셀)")
    ap.add_argument("--hole-tol", type=float, default=18, help="안쪽 배경은 이 값보다 배경색에 가까울 때만 지운다(흰 무늬를 지키려고 더 엄격하게)")
    o = ap.parse_args()

    im = Image.open(o.src).convert("RGB")
    a = np.asarray(im).astype(np.float32)
    bg = border_color(a)
    dist = np.sqrt(((a - bg) ** 2).sum(axis=2))
    bg_like = dist < o.tol
    lab, n = components(bg_like)
    h, w = bg_like.shape
    edge_labels = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    sizes = np.bincount(lab.ravel(), minlength=n + 1)
    sums = np.bincount(lab.ravel(), weights=dist.ravel(), minlength=n + 1)
    remove = np.zeros(n + 1, bool)
    for i in range(1, n + 1):
        if i in edge_labels:
            remove[i] = True
        elif sizes[i] >= o.min_hole and sums[i] / sizes[i] < o.hole_tol:
            remove[i] = True
    bgmask = remove[lab]
    fg = Image.fromarray(((~bgmask) * 255).astype(np.uint8))
    fg = fg.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.MaxFilter(3))  # 잡티 제거
    alpha = fg.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.2))
    rgba = im.convert("RGBA"); rgba.putalpha(alpha)
    bbox = alpha.point(lambda p: 255 if p > 8 else 0).getbbox()
    if bbox:
        pad = 6
        rgba = rgba.crop((max(bbox[0] - pad, 0), max(bbox[1] - pad, 0), min(bbox[2] + pad, w), min(bbox[3] + pad, h)))
    rgba.save(o.out)
    print("배경색", bg.round().astype(int).tolist(), "크기", rgba.size, "저장", o.out)

    if o.preview:
        W, H = rgba.size
        prev = Image.new("RGB", (W * 3 + 40, H + 20), (255, 255, 255))
        navy = Image.new("RGB", (W, H), (16, 37, 92)); navy.paste(rgba, (0, 0), rgba)
        chk = Image.new("RGB", (W, H), (255, 255, 255)); dr = ImageDraw.Draw(chk)
        for yy in range(0, H, 16):
            for xx in range(0, W, 16):
                if (xx // 16 + yy // 16) % 2:
                    dr.rectangle([xx, yy, xx + 15, yy + 15], fill=(205, 205, 205))
        chk.paste(rgba, (0, 0), rgba)
        cream = Image.new("RGB", (W, H), (246, 236, 221)); cream.paste(rgba, (0, 0), rgba)
        for i, p in enumerate([navy, chk, cream]):
            prev.paste(p, (10 + i * (W + 10), 10))
        prev.save(o.preview); print("미리보기", o.preview)


if __name__ == "__main__":
    main()
