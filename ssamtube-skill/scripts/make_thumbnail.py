#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""후니킴 채널 썸네일(1280x720)을 설정 파일 하나로 만든다.

  python3 make_thumbnail.py thumbnail.json

설정 항목은 templates/thumbnail.json 참고. 필요한 것: Pillow, Pretendard 글꼴(otf).
"""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

CREAM, GREEN, INK, YEL, RED, WHITE = (246, 236, 221), (31, 92, 74), (31, 42, 40), (247, 210, 74), (217, 72, 43), (255, 255, 255)
S = 2  # 2배로 그린 뒤 줄여서 가장자리를 부드럽게 한다


def main(cfg_path):
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    base = os.path.dirname(os.path.abspath(cfg_path))
    path = lambda p: p if not p or os.path.isabs(p) else os.path.join(base, p)
    fd = path(cfg["font_dir"])
    F = lambda w, s: ImageFont.truetype(os.path.join(fd, f"Pretendard-{w}.otf"), s)
    W, H = 1280 * S, 720 * S
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)

    def paste_character():
        ch_path = path(cfg.get("character", ""))
        if not ch_path or not os.path.exists(ch_path):
            return
        rb = Image.open(ch_path).convert("RGBA")
        rh = int(cfg.get("character_height", 380)) * S
        rb = rb.resize((int(rb.width * rh / rb.height), rh), Image.LANCZOS)
        x = W - rb.width - int(cfg.get("character_right", 20)) * S
        y = H - rh - int(cfg.get("character_bottom", 8)) * S
        im.paste(rb, (x, y), rb)

    behind = cfg.get("character_behind_card", False)
    if not isinstance(behind, bool):
        raise ValueError("character_behind_card 값은 true 또는 false여야 합니다.")
    if behind:
        paste_character()

    # 결과물 캡처 카드의 여백은 회전한 뒤의 테두리를 기준으로 한다.
    card_path = path(cfg.get("card_image", ""))
    if card_path and os.path.exists(card_path):
        mp = Image.open(card_path).convert("RGB")
        x0, y0, x1, y1 = cfg.get("card_crop", [0, 0, 1, 1])
        mw, mh = mp.size
        crop = mp.crop((int(mw * x0), int(mh * y0), int(mw * x1), int(mh * y1)))
        cw = int(cfg.get("card_width", 430)) * S
        ch = int(cw * crop.height / crop.width)
        crop = crop.resize((cw, ch), Image.LANCZOS)
        card = Image.new("RGBA", (cw + 24 * S, ch + 24 * S), (0, 0, 0, 0))
        ImageDraw.Draw(card).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 28 * S, fill=WHITE)
        m = Image.new("L", crop.size, 0)
        ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 18 * S, fill=255)
        card.paste(crop, (12 * S, 12 * S), m)
        card = card.rotate(float(cfg.get("card_rotate", -5)), expand=True, resample=Image.BICUBIC)
        pad = 60 * S
        al = Image.new("L", (card.width + 2 * pad, card.height + 2 * pad), 0)
        al.paste(card.split()[3].point(lambda v: int(v * 0.30)), (pad, pad))
        al = al.filter(ImageFilter.GaussianBlur(14 * S))
        cx = W - card.width - int(cfg.get("card_right", 14)) * S
        cy = int(cfg.get("card_top", 40)) * S
        im.paste(Image.new("RGB", al.size, (60, 50, 30)), (cx - pad + 6 * S, cy - pad + 14 * S), al)
        im.paste(card, (cx, cy), card)

    if not behind:
        paste_character()

    x0 = 64 * S
    # 칩
    f = F("Bold", 38 * S); t = cfg.get("chip", "선생님을 위한 10분"); tw = d.textlength(t, font=f)
    d.rounded_rectangle((x0, 56 * S, x0 + tw + 56 * S, 128 * S), 14 * S, fill=GREEN)
    d.text((x0 + 28 * S, 92 * S), t, font=f, fill=WHITE, anchor="lm")
    # 제목 첫 줄: 진녹색 + 노란 형광펜(글자 아래쪽 절반)
    t1 = cfg["title1"]; size1 = 106
    while size1 > 60 and d.textlength(t1, font=F("Black", size1 * S)) > 700 * S:
        size1 -= 4
    f1 = F("Black", size1 * S); w1 = d.textlength(t1, font=f1)
    top = 176 * S; asc, desc = f1.getmetrics()
    d.rectangle((x0 - 10 * S, top + int(asc * 0.62), x0 + w1 + 4 * S, top + int(asc * 0.98)), fill=YEL)
    d.text((x0, top), t1, font=f1, fill=GREEN)
    # 제목 둘째 줄
    t2 = cfg.get("title2", ""); size2 = 96
    while size2 > 56 and d.textlength(t2, font=F("Black", size2 * S)) > 700 * S:
        size2 -= 4
    d.text((x0, 318 * S), t2, font=F("Black", size2 * S), fill=INK)
    # 부제 두 줄: 먹색, 주황빨강
    f3 = F("Bold", 48 * S)
    if cfg.get("sub1"):
        d.text((x0, 488 * S), cfg["sub1"], font=f3, fill=INK)
    if cfg.get("sub2"):
        d.text((x0, 556 * S), cfg["sub2"], font=f3, fill=RED)

    out = path(cfg.get("out", "thumbnail.png"))
    im.resize((1280, 720), Image.LANCZOS).save(out)
    print("저장:", out)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
