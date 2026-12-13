#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""받아쓰기 결과를 대본과 문장별로 비교해 다시 만들 문장을 찾는다.

  python3 check_transcript.py script.json transcripts.json [--min 0.85]

transcripts.json 형식(둘 다 됨):
  {"s01": "장면 전체 받아쓰기 글", "s03_2": "다시 만든 문장 하나의 받아쓰기 글"}
  - 키가 장면 id면 장면 안에서 문장마다 가장 비슷한 구간을 찾아 비교한다.
  - 키가 <장면 id>_<문장 번호>면 그 문장과 바로 비교한다.

비교는 띄어쓰기와 문장부호를 빼고 글자로 한다. 받아쓰기가 숫자를 아라비아 숫자로 적을 수 있어서
say(읽는 소리)와 show(화면 표기) 둘 다와 비교해 더 높은 값을 쓴다.
알파벳이 받아 적힌 문장은 영어식으로 읽었을 가능성이 있어 따로 표시한다.
"""
import argparse, difflib, json, re, sys


def norm(s):
    return re.sub(r"[\s\.,!?\"'「」『』()\[\]·:;~\-|…]", "", s).lower()


def best_window(sent, text):
    """text 안에서 sent와 가장 비슷한 구간의 유사도와 그 구간."""
    n = len(sent)
    if not text or not n:
        return 0.0, ""
    best, frag = 0.0, ""
    for L in {max(1, int(n * 0.8)), n, int(n * 1.2) + 1}:
        step = max(1, L // 6)
        for i in range(0, max(1, len(text) - L + 1), step):
            w = text[i:i + L]
            r = difflib.SequenceMatcher(None, sent, w).ratio()
            if r > best:
                best, frag = r, w
    return best, frag


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("script"); ap.add_argument("transcripts")
    ap.add_argument("--min", type=float, default=0.85)
    o = ap.parse_args()
    sc = json.load(open(o.script, encoding="utf-8"))
    tr = json.load(open(o.transcripts, encoding="utf-8"))
    bad, total = [], 0
    for scene in sc["scenes"]:
        sid = scene["id"]
        whole = norm(tr.get(sid, ""))
        for i, line in enumerate(scene["lines"]):
            key = f"{sid}_{i}"
            if key in tr:
                heard_raw = tr[key]; heard = norm(heard_raw)
                r = max(difflib.SequenceMatcher(None, norm(line["say"]), heard).ratio(),
                        difflib.SequenceMatcher(None, norm(line["show"]), heard).ratio())
            elif whole:
                r1, f1 = best_window(norm(line["say"]), whole)
                r2, f2 = best_window(norm(line["show"]), whole)
                r, heard = (r1, f1) if r1 >= r2 else (r2, f2)
                heard_raw = heard
            else:
                continue
            total += 1
            eng = bool(re.search(r"[a-zA-Z]{2,}", heard_raw))
            flag = r < o.min or eng
            mark = "다시" if flag else "통과"
            print(f"[{mark}] {key} 유사도 {r:.2f}{' 알파벳 있음' if eng else ''}")
            if flag:
                print(f"    대본: {line['say']}")
                print(f"    들림: {heard_raw}")
                bad.append(key)
    print(f"\n비교한 문장 {total}개, 다시 볼 문장 {len(bad)}개: {', '.join(bad) if bad else '없음'}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
