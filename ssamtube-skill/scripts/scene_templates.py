# -*- coding: utf-8 -*-
"""후니킴 채널 장면 틀 두 가지와 자막 그림. motion_engine.py와 함께 쓴다.

  FONT_DIR=<Pretendard 폴더> python3 scene_templates.py demo <출력 폴더> [캐릭터.png] [녹화 캡처.png]

demo는 개념 설명형 한 장, 화면 따라 하기형 한 장, 그리고 짧은 시험 영상(3초)을 만든다.
장면 함수는 (fr, t) 를 받아 프레임 한 장을 그린다. fr.appear(그림, x, y, t, 나타날 시각)로 요소를 띄운다.
"""
import functools, os, sys
from PIL import Image, ImageDraw
from motion_engine import *

LBLUE = (176, 190, 228)
SX, SY, SW, SH = 230, 116, 1460, 824   # 화면 녹화가 들어가는 자리(overlay_recording.py --slot 과 같게)


def bg_cream(topic):
    """개념 설명형 배경: 크림색, 왼쪽 위 ALLUSER + 주제."""
    im = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(im)
    a = T("ALLUSER", "Black", 30, GREEN); im.paste(a, (80, 52), a)
    b = T(topic, "SemiBold", 28, GRAY); im.paste(b, (80 + a.width + 14, 54), b)
    d.rounded_rectangle((80, 100, 140, 106), 3, fill=YEL)
    return im


def bg_navy(num, title, en=None, cap=""):
    """화면 따라 하기형 배경: 남색, 노란 번호 칩과 소제목. num은 숫자나 '3-3' 같은 글자."""
    im = Image.new("RGB", (W, H), NAVY)
    c = numchip(num, 64) if isinstance(num, int) else pill(str(num), "Bold", 30, INK, YEL, 20, 12)
    im.paste(c, (80, 30 if isinstance(num, int) else 32), c)
    tx0 = 164 if isinstance(num, int) else 80 + c.width + 22
    t = T(title, "ExtraBold", 44, WHITE); im.paste(t, (tx0, 34), t)
    if en:
        e = T(en, "Medium", 28, LBLUE); im.paste(e, (tx0 + t.width + 22, 50), e)
    if cap:
        r = T(cap, "Medium", 28, LBLUE); im.paste(r, (W - 80 - r.width, 48), r)
    return im


@functools.lru_cache(None)
def screen_mask():
    m = Image.new("L", (SW, SH), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, SW - 1, SH - 1), 22, fill=255)
    return m


def screen(img):
    """캡처 한 장을 녹화 자리 크기로 맞춘다. 시안과 썸네일용이다. 실습 장면은 overlay_recording.py로 실제 녹화를 넣는다."""
    im = img.convert("RGB").resize((SW, SH), Image.LANCZOS).convert("RGBA")
    im.putalpha(screen_mask())
    return im


@functools.lru_cache(None)
def character(path, h):
    r = Image.open(path).convert("RGBA")
    return r.resize((int(r.width * h / r.height), h), Image.LANCZOS)


@functools.lru_cache(None)
def subtitle(text, dark):
    """자막 그림. dark=True(남색 장면)는 흰 글자만, 크림 장면은 흰 상자 안 먹색 글자."""
    if dark:
        return T(text, "Bold", 48, WHITE)
    t = T(text, "Bold", 46, INK)
    b = box(t.width + 64, t.height + 28, 22, (255, 253, 248)).copy()
    b.alpha_composite(t, (32, 13))
    return b


def put_subtitle(fr, text, dark):
    im = subtitle(text, dark)
    fr.put(im, (W - im.width) // 2, 968 if dark else 958, 1.0)


def label(text):
    """녹화 위 노란 알약 라벨. 예: '작업 시간 10분 54초'"""
    return pill(text, "Bold", 34, INK, YEL)


def demo(out, char_path=None, shot_path=None):
    os.makedirs(out, exist_ok=True)
    # 1) 개념 설명형
    bg = bg_cream("새 모델 소개")
    title = T("새로 되는 일은 두 갈래", "Black", 84, GREEN)
    hl_bar = hl(title.width * 0.45, 30)

    def concept(fr, t):
        fr.wipe(hl_bar, 160 + title.width * 0.52, 300 + 62, t, 0.6)
        fr.appear(title, 160, 300, t, 0.1)
        for i, (n, s) in enumerate([(1, "보고 듣는 일"), (2, "만드는 일")]):
            c = box(620, 180, 28, WHITE, shadow=12).copy()
            c.alpha_composite(numchip(n, 72, YEL, INK, True), (24 + 36, 24 + 54))
            tx = T(s, "ExtraBold", 54, INK); c.alpha_composite(tx, (24 + 140, 24 + 58))
            fr.appear(c, 140 + i * 680, 470, t, 0.9 + i * 0.4)
        if char_path:
            fr.appear(character(char_path, 420), W - 420, H - 440, t, 0.5)
        put_subtitle(fr, "새로 되는 일은 두 갈래예요.", False)

    g = Fr(bg, False); concept(g, 3.0); g.im.save(os.path.join(out, "demo_concept.png"))
    # 2) 화면 따라 하기형
    bg2 = bg_navy(1, "영상 보기", "Video understanding", "새 모델에서만 되는 것")
    if shot_path and os.path.exists(shot_path):
        shot = screen(Image.open(shot_path))
    else:
        ph = Image.new("RGB", (SW, SH), PAPER); d = ImageDraw.Draw(ph)
        d.text((60, 60), "녹화 자리 1460x824", font=F("Bold", 48), fill=GRAY)
        shot = screen(ph)

    def follow(fr, t):
        fr.put(shot, SX, SY)
        fr.appear(label("작업 시간 10분 54초"), SX + SW - 420, SY + 30, t, 0.5)
        put_subtitle(fr, "10분 54초 뒤에 자료가 나왔어요.", True)

    g = Fr(bg2, False); follow(g, 3.0); g.im.save(os.path.join(out, "demo_screen.png"))
    v = Video(os.path.join(out, "demo_concept.mp4")); v.scene(concept, 3.0, bg); v.close()
    print("저장:", out)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "demo":
        demo(sys.argv[2], *(sys.argv[3:5]))
    else:
        sys.exit(__doc__)
