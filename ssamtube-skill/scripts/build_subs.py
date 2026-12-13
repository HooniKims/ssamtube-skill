#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""대본(script.json)과 시각표(timing.json)로 자막 SRT, 챕터, 대본 문서를 만든다.

  python3 build_subs.py script.json timing.json <출력 폴더> [이름 앞머리]

- 자막: show 글자를 쓴다. show 안의 | 자리에서 나눈다. | 가 없고 22자를 넘으면 쉼표나 띄어쓰기에서 나눈다.
  나눈 조각의 시간은 글자 수에 비례해 나눈다.
- 챕터: 장면의 chapter(없으면 title)와 장면 시작 시각. 유튜브 규칙에 맞는지(0:00 시작, 3개 이상, 10초 이상) 확인한다.
- 대본 문서: 장면별 show 문장(| 는 띄어쓰기로 바꿈).
"""
import json, os, sys

MAXC = 22


def mmss(t):
    t = int(t); h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m}:{s:02d}"


def ts(t):
    ms = int(round(t * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def split_auto(text):
    if len(text) <= MAXC:
        return [text]
    mid = len(text) / 2
    cands = [i for i, c in enumerate(text) if c == "," and 0 < i < len(text) - 1]
    if not cands:
        cands = [i for i, c in enumerate(text) if c == " "]
    if not cands:
        return [text]
    i = min(cands, key=lambda k: abs(k - mid))
    a, b = text[:i + 1].strip(), text[i + 1:].strip()
    return split_auto(a) + split_auto(b)


def cues(show):
    if "|" in show:
        return [p.strip() for p in show.split("|") if p.strip()]
    return split_auto(show)


def main(script_path, timing_path, out_dir, prefix=""):
    sc = json.load(open(script_path, encoding="utf-8"))
    tm = json.load(open(timing_path, encoding="utf-8"))["scenes"]
    os.makedirs(out_dir, exist_ok=True)
    srt, chap, md, n = [], [], [f"# {sc.get('title', '내레이션 대본')}", ""], 1
    for k, scene in enumerate(sc["scenes"]):
        sid = scene["id"]; info = tm[sid]; st = info["start"]
        chap.append((st, scene.get("chapter") or scene["title"]))
        md += [f"## {k + 1:02d}. {scene['title']} ({mmss(st)})", ""]
        for (a, b), line in zip(info["sents"], scene["lines"]):
            md.append(line["show"].replace("|", " "))
            parts = cues(line["show"]); tot = sum(len(p) for p in parts) or 1; t = a
            for p in parts:
                d = (b - a) * len(p) / tot
                srt += [str(n), f"{ts(st + t)} --> {ts(st + t + d)}", p, ""]; n += 1; t += d
        md.append("")
    open(os.path.join(out_dir, prefix + "subtitles.srt"), "w", encoding="utf-8").write("\n".join(srt))
    open(os.path.join(out_dir, prefix + "chapters.txt"), "w", encoding="utf-8").write("\n".join(f"{mmss(t)} {c}" for t, c in chap))
    open(os.path.join(out_dir, prefix + "script.md"), "w", encoding="utf-8").write("\n".join(md))
    # 유튜브 챕터 규칙 확인
    warn = []
    if chap and int(chap[0][0]) != 0:
        warn.append("첫 챕터가 0:00이 아님(첫 장면 시작을 0으로 두세요)")
    if len(chap) < 3:
        warn.append("챕터가 3개보다 적음")
    for (t0, c0), (t1, _) in zip(chap, chap[1:]):
        if t1 - t0 < 10:
            warn.append(f"10초보다 짧은 챕터: {c0} ({t1 - t0:.1f}초)")
    print(f"자막 {n - 1}개, 챕터 {len(chap)}개 저장: {out_dir}")
    for w in warn:
        print("주의:", w)
    long = [c for c in srt[2::4] if len(c) > MAXC + 6]
    if long:
        print(f"주의: {MAXC + 6}자가 넘는 자막 {len(long)}개. show에 | 로 나눌 곳을 표시하세요.")


if __name__ == "__main__":
    if len(sys.argv) not in (4, 5):
        sys.exit(__doc__)
    main(*sys.argv[1:])
