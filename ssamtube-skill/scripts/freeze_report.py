#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""영상에서 같은 프레임이 이어지는 구간(멈춤)을 찾는다. 녹화 구간이 뚝뚝 끊기지 않는지 볼 때 쓴다.

  python3 freeze_report.py <영상.mp4> [--from 초] [--to 초] [--frames 4]

- ffmpeg freezedetect로 --frames 장 넘게 거의 같은 화면이 이어진 구간을 모두 적는다.
- 결과물이 원래 멈춰 있는 대목(멈춰 둔 지도, 확대해 둔 화면, 글자 카드)은 정상이다.
  움직여야 할 대목에서 멈춤이 자주 나오면, 캡처를 이어 붙였거나 녹화 프레임이 빠진 것이다.
필요한 것: ffmpeg, ffprobe
"""
import argparse, json, re, subprocess


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("video"); ap.add_argument("--from", dest="t0", type=float, default=0)
    ap.add_argument("--to", dest="t1", type=float, default=None)
    ap.add_argument("--frames", type=int, default=4, help="이 장수보다 길게 같은 화면이면 멈춤으로 본다")
    ap.add_argument("--noise", default="0.001", help="같은 화면으로 볼 차이(작을수록 엄격)")
    o = ap.parse_args()
    pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                    "stream=avg_frame_rate:format=duration", "-of", "json", o.video],
                                   capture_output=True, text=True).stdout)
    num, den = pr["streams"][0]["avg_frame_rate"].split("/")
    fps = float(num) / float(den or 1)
    dur = float(pr["format"]["duration"])
    t1 = o.t1 if o.t1 is not None else dur
    d = (o.frames + 0.5) / fps
    cmd = ["ffmpeg", "-hide_banner", "-ss", str(o.t0), "-t", str(t1 - o.t0), "-i", o.video,
           "-vf", f"freezedetect=n={o.noise}:d={d:.4f}", "-map", "0:v:0", "-f", "null", "-"]
    err = subprocess.run(cmd, capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r"freeze_start: ([\d\.]+)", err)]
    ends = [float(x) for x in re.findall(r"freeze_end: ([\d\.]+)", err)]
    print(f"영상 {dur:.2f}초, {fps:.2f}fps, 확인 구간 {o.t0:.1f}~{t1:.1f}초, 기준 {o.frames}장 초과")
    if not starts:
        print("멈춤 구간 없음")
        return
    tot = 0.0
    for i, s in enumerate(starts):
        e = ends[i] if i < len(ends) else t1 - o.t0
        tot += e - s
        print(f"  {o.t0 + s:8.2f} ~ {o.t0 + e:8.2f}초 ({(e - s) * fps:5.0f}장)")
    print(f"멈춤 {len(starts)}곳, 합계 {tot:.1f}초 / 구간 {t1 - o.t0:.1f}초")


if __name__ == "__main__":
    main()
