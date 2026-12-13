#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""장면별 내레이션 음성에 쉼을 넣어 이어 붙이고 문장 시각표를 만든다.

  python3 assemble_narration.py script.json <음성 폴더> <출력 폴더>

음성 폴더에서 장면마다 아래 순서로 파일을 찾는다(mp3, wav, m4a).
  1) 문장별 파일: <장면 id>_<문장 번호(0부터)>.mp3  ← 다시 만든 문장은 이 이름으로 두면 장면 파일보다 먼저 쓴다
  2) 장면 파일:  <장면 id>.mp3  → 문장 수에 맞게 가장 긴 무음 자리에서 자른다

출력: narration.wav(44.1kHz 모노), timing.json
  timing.json = {"scenes": {id: {"start": 초, "dur": 초, "sents": [[시작, 끝], ...]}}, "total": 초}
  sents는 장면 시작 기준 시각이다.

쉼(초): 장면 앞 0.55, 문장 사이 0.42, 장면 끝 0.9. 문장마다 "hold"를 적으면 그만큼 더 쉰다.
필요한 것: ffmpeg, numpy
"""
import json, os, subprocess, sys, wave
import numpy as np

SR = 44100
LEAD, GAP, TAIL = 0.55, 0.42, 0.9
EXTS = (".mp3", ".wav", ".m4a")


def load(path):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float32) / 32768.0


def find(folder, stem):
    for e in EXTS:
        p = os.path.join(folder, stem + e)
        if os.path.exists(p):
            return p
    return None


def fade(seg, ms=10):
    n = min(int(SR * ms / 1000), len(seg) // 2)
    if n <= 0:
        return seg
    seg = seg.copy(); r = np.linspace(0, 1, n, dtype=np.float32)
    seg[:n] *= r; seg[-n:] *= r[::-1]
    return seg


def trim(s, thr=0.01):
    nz = np.where(np.abs(s) > thr)[0]
    if not len(nz):
        return s
    return fade(s[max(0, nz[0] - int(0.03 * SR)):min(len(s), nz[-1] + int(0.08 * SR))])


def split_by_silence(x, n):
    """x를 n개 문장으로 나눈다. 20ms 창의 소리 크기로 무음 구간을 찾아 가장 긴 n-1곳에서 자른다."""
    if n <= 1:
        return [x]
    hop = int(0.02 * SR)
    frames = len(x) // hop
    rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(frames)])
    quiet = rms < max(0.008, np.percentile(rms, 20) * 1.5)
    runs, start = [], None
    for i, q in enumerate(quiet):
        if q and start is None:
            start = i
        if (not q or i == frames - 1) and start is not None:
            end = i if not q else i + 1
            if start > 0 and end < frames:  # 앞뒤 끝의 무음은 제외
                runs.append((end - start, start, end))
            start = None
    if len(runs) < n - 1:
        sys.exit(f"무음 자리가 {len(runs)}곳뿐이라 {n}문장으로 나눌 수 없음. 문장별 파일로 나눠 주세요.")
    cuts = sorted(((s + e) // 2) * hop for _, s, e in sorted(runs, reverse=True)[:n - 1])
    b = [0] + cuts + [len(x)]
    return [x[b[i]:b[i + 1]] for i in range(n)]


def main(script_path, audio_dir, out_dir):
    sc = json.load(open(script_path, encoding="utf-8"))
    os.makedirs(out_dir, exist_ok=True)
    parts, info, pos = [], {}, 0.0
    for scene in sc["scenes"]:
        sid, lines = scene["id"], scene["lines"]
        whole = find(audio_dir, sid)
        segs = split_by_silence(load(whole), len(lines)) if whole else [None] * len(lines)
        for i in range(len(lines)):
            p = find(audio_dir, f"{sid}_{i}")
            if p:
                segs[i] = load(p)
            if segs[i] is None:
                sys.exit(f"음성 없음: {sid} 문장 {i}")
        t = LEAD; buf = [np.zeros(int(LEAD * SR), np.float32)]; sents = []
        for i, s in enumerate(segs):
            s = trim(s); d = len(s) / SR
            sents.append([round(t, 3), round(t + d, 3)])
            buf.append(s); t += d
            g = (GAP if i < len(segs) - 1 else TAIL) + float(lines[i].get("hold", 0))
            buf.append(np.zeros(int(g * SR), np.float32)); t += g
        seg = np.concatenate(buf); dur = len(seg) / SR
        info[sid] = {"start": round(pos, 3), "dur": round(dur, 3), "sents": sents}
        parts.append(seg); pos += dur
        print(f"{sid}: {dur:6.2f}초, 문장 {len(sents)}개")
    audio = np.concatenate(parts)
    pcm = (np.clip(audio, -1, 1) * 32767).astype(np.int16)
    with wave.open(os.path.join(out_dir, "narration.wav"), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())
    json.dump({"scenes": info, "total": round(pos, 3)}, open(os.path.join(out_dir, "timing.json"), "w"), ensure_ascii=False, indent=1)
    print(f"전체 {pos:.1f}초 ({int(pos // 60)}분 {pos % 60:.0f}초)")


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
