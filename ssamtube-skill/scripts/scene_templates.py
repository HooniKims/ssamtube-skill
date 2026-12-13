# -*- coding: utf-8 -*-
"""후니킴 채널 장면 틀 두 가지와 자막 그림. motion_engine.py와 함께 쓴다.

  FONT_DIR=<Pretendard 폴더> python3 scene_templates.py demo <출력 폴더> [캐릭터.png] [녹화 캡처.png]

demo의 고정 캐릭터는 개념 설명형 정지 시안에만 넣는다. 시험 영상에는 넣지 않는다.
장면 함수는 (fr, t) 를 받아 프레임 한 장을 그린다. fr.appear(그림, x, y, t, 나타날 시각)로 요소를 띄운다.
"""
import functools, hashlib, math, os, sys
from pathlib import Path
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
    """정지 시안 전용. 본편에서는 ActorSequence를 쓴다."""
    r = Image.open(path).convert("RGBA")
    return r.resize((int(r.width * h / r.height), h), Image.LANCZOS)


class ActorSequence:
    """개념 장면용 연기 원본을 대사의 지정 시각에 맞춰 한 번 재생한다."""

    def __init__(self, scene, timing, root="."):
        if scene.get("layout") != "concept":
            raise ValueError("본편 캐릭터는 concept 장면에서만 쓸 수 있습니다.")
        cfg = scene.get("actor")
        if not isinstance(cfg, dict):
            raise ValueError("actor 설정이 필요합니다.")

        def integer(key, low, high):
            value = cfg.get(key)
            if type(value) is not int or not low <= value <= high:
                raise ValueError(f"actor.{key} 범위는 정수 {low}~{high}입니다.")
            return value

        def seconds(value, name):
            if type(value) not in (int, float) or not math.isfinite(value) or value < 0:
                raise ValueError(f"{name} 값은 0 이상의 유한한 초여야 합니다.")
            return value

        count = integer("count", 3, 10000)
        self.fps = integer("fps", 1, FPS)
        contact = integer("contact_frame", 0, count - 1)
        duration = seconds(timing.get("dur"), "dur")
        sentences = timing.get("sents")
        if not isinstance(sentences, (list, tuple)) or not sentences:
            raise ValueError("장면의 문장 시각표 sents가 필요합니다.")
        line = integer("line", 0, len(sentences) - 1)
        span = sentences[line]
        if not isinstance(span, (list, tuple)) or len(span) != 2:
            raise ValueError(f"sents[{line}]에 문장의 시작과 끝 시각이 필요합니다.")
        begin, end = span
        cue = seconds(begin, "문장 시작") + seconds(cfg.get("offset"), "offset")
        if not cue < seconds(end, "문장 끝") <= duration:
            raise ValueError("동기화 시각이 문장 밖이거나 문장이 장면을 벗어납니다.")

        # 원본 i번이 처음 보이는 출력 틱은 ceil(i * FPS / 원본 fps).
        # 지정 프레임을 가장 가까운 출력 틱에 맞춘 뒤 정수로만 진행한다.
        self.start = round(cue * FPS) - math.ceil(contact * FPS / self.fps)
        # 반 틱 경계에서도 장면 길이와 맞도록 시작 틱을 포함한 종료 시각을 반올림한다.
        hold = seconds(cfg.get("hold", 0), "hold")
        end_tick = round(self.start + (count / self.fps + hold) * FPS)
        last_tick = self.start + math.ceil((count - 1) * FPS / self.fps)
        self.stop = max(end_tick, last_tick + 1)
        if self.start < 0 or self.stop > round(duration * FPS):
            raise ValueError("재생 구간이 장면을 벗어납니다.")

        folder = cfg.get("frames")
        if not isinstance(folder, str) or not folder.strip():
            raise ValueError("actor.frames에 연속 PNG 폴더를 지정하세요.")
        directory = Path(root) / folder
        self.paths = [directory / f"{i:04d}.png" for i in range(count)]
        if sorted(directory.glob("*.png")) != self.paths:
            raise ValueError(f"{directory}에 0000.png부터 {count - 1:04d}.png까지 정확히 필요합니다.")

        size, distinct = None, set()
        for path in self.paths:
            with Image.open(path) as im:
                if im.format != "PNG" or im.mode != "RGBA" or im.is_animated:
                    raise ValueError(f"{path} 파일은 단일 RGBA PNG여야 합니다.")
                if size is not None and im.size != size:
                    raise ValueError(f"{path} 캔버스 크기가 달라졌습니다.")
                size = im.size
                alpha = im.getchannel("A")
                low, high = alpha.getextrema()
                if low != 0 or high == 0:
                    raise ValueError(f"{path}에 투명 배경과 보이는 피사체가 모두 필요합니다.")
                if len(distinct) < 3:
                    # 통째 정수 이동과 투명 영역의 숨은 RGB 차이는 동작이 아니다.
                    visible = im.crop(alpha.getbbox()).convert("RGBa")
                    distinct.add((visible.size, hashlib.sha256(visible.tobytes()).digest()))
        if len(distinct) < 3:
            raise ValueError("통째 이동을 제외하면 서로 다른 연기 프레임이 3장 미만입니다.")

        def point(key, bounds):
            p = cfg.get(key)
            if not isinstance(p, (list, tuple)) or len(p) != 2 or any(
                    type(v) is not int or not 0 <= v < bound for v, bound in zip(p, bounds)):
                raise ValueError(f"actor.{key}에 영역 안의 정수 좌표 [x, y]가 필요합니다.")
            return p

        ax, ay = point("anchor", size)
        x, y = point("at", (W, H))
        self.x, self.y = x - ax, y - ay
        if self.x < 0 or self.y < 0 or self.x + size[0] > W or self.y + size[1] > H:
            raise ValueError("연기 캔버스가 출력 화면을 벗어납니다.")

    def _read(self, index):
        with Image.open(self.paths[index]) as im:
            return im.copy()

    def draw(self, fr, t):
        """장면 상대 시각(초)에 합성한 원본 번호를 돌려준다. 구간 밖은 None."""
        tick = round(t * FPS)
        if not self.start <= tick < self.stop:
            return None
        index = min((tick - self.start) * self.fps // FPS, len(self.paths) - 1)
        fr.put(lambda: self._read(index), self.x, self.y, key=(self, index))
        return index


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

    def concept(fr, t, still=False):
        fr.wipe(hl_bar, 160 + title.width * 0.52, 300 + 62, t, 0.6)
        fr.appear(title, 160, 300, t, 0.1)
        for i, (n, s) in enumerate([(1, "보고 듣는 일"), (2, "만드는 일")]):
            c = box(620, 180, 28, WHITE, shadow=12).copy()
            c.alpha_composite(numchip(n, 72, YEL, INK, True), (24 + 36, 24 + 54))
            tx = T(s, "ExtraBold", 54, INK); c.alpha_composite(tx, (24 + 140, 24 + 58))
            fr.appear(c, 140 + i * 680, 470, t, 0.9 + i * 0.4)
        if still and char_path:
            fr.put(character(char_path, 420), W - 420, H - 440)
        put_subtitle(fr, "새로 되는 일은 두 갈래예요.", False)

    g = Fr(bg, False); concept(g, 3.0, still=True); g.im.save(os.path.join(out, "demo_concept.png"))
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
