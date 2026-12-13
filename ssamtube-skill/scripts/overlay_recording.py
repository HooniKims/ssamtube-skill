#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""화면 녹화의 한 구간을 장면 배경 그림의 카드 자리에 1배속 그대로 넣어 장면 영상을 만든다.

  python3 overlay_recording.py --bg 장면배경.png --rec 녹화.mp4 --start 54.5 --dur 12 \
      --crop 0,114,1920,916 --slot 230,116,1460,824 --out clip.mp4 [--fps 60] [--radius 22] [--slot-fill 081418] [--audio 소리.wav]

- --crop: 녹화에서 남길 부분 x,y,w,h. 위쪽 탭·주소줄과 아래쪽 입력창을 잘라 낸다.
- --slot: 배경 그림에서 녹화가 들어갈 자리 x,y,w,h. 남은 부분은 비율을 지켜 자리에 맞추고 가운데에 둔다.
- 모서리는 --radius 픽셀만큼 둥글게 한다.
- 정지 화면을 이어 붙이지 않는다. 녹화의 프레임을 그대로 쓰고 출력 fps에 맞춘다.
- 배경 그림 위에 글자나 라벨을 더 얹고 싶으면, 투명 PNG를 --top 으로 주면 녹화 위에 덮는다.
필요한 것: ffmpeg
"""
import argparse, subprocess, tempfile, os
from PIL import Image, ImageDraw


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--bg", required=True); ap.add_argument("--rec", required=True)
    ap.add_argument("--start", type=float, required=True); ap.add_argument("--dur", type=float, required=True)
    ap.add_argument("--crop", required=True); ap.add_argument("--slot", required=True)
    ap.add_argument("--out", required=True); ap.add_argument("--fps", type=int, default=60)
    ap.add_argument("--radius", type=int, default=22); ap.add_argument("--top", default=None)
    ap.add_argument("--audio", default=None)
    ap.add_argument("--slot-fill", default="", help="녹화 비율이 자리와 달라 남는 곳을 채울 색(예: 081418). 비우면 배경 그림이 보인다")
    o = ap.parse_args()
    cx, cy, cw, ch = map(int, o.crop.split(","))
    sx, sy, sw, sh = map(int, o.slot.split(","))
    # 비율을 지켜 자리에 맞춤(짝수 크기)
    scale = min(sw / cw, sh / ch)
    tw, th = int(cw * scale) // 2 * 2, int(ch * scale) // 2 * 2
    ox, oy = sx + (sw - tw) // 2, sy + (sh - th) // 2
    pad = ""
    if o.slot_fill:  # 자리 전체를 채우고 그 안 가운데에 녹화
        pad = f",pad={sw}:{sh}:{(sw - tw) // 2}:{(sh - th) // 2}:color=0x{o.slot_fill}"
        tw, th, ox, oy = sw, sh, sx, sy
    tmp = tempfile.mkdtemp()
    mask = os.path.join(tmp, "mask.png")
    m = Image.new("L", (tw, th), 0)
    ImageDraw.Draw(m).rounded_rectangle((0, 0, tw - 1, th - 1), o.radius, fill=255)
    m.save(mask)
    cmd = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "warning",
           "-loop", "1", "-framerate", str(o.fps), "-t", str(o.dur), "-i", o.bg,
           "-ss", str(o.start), "-t", str(o.dur + 0.5), "-i", o.rec,
           "-loop", "1", "-framerate", str(o.fps), "-t", str(o.dur), "-i", mask]
    fc = [f"[1:v]crop={cw}:{ch}:{cx}:{cy},scale={int(cw * scale) // 2 * 2}:{int(ch * scale) // 2 * 2}:flags=lanczos{pad},fps={o.fps},format=rgba[r]",
          "[2:v]format=gray[m]", "[r][m]alphamerge[rm]",
          f"[0:v]format=rgba[b]", f"[b][rm]overlay={ox}:{oy}:shortest=0[v0]"]
    last = "v0"
    if o.top:
        cmd += ["-loop", "1", "-framerate", str(o.fps), "-t", str(o.dur), "-i", o.top]
        fc.append(f"[{last}][3:v]overlay=0:0[v1]"); last = "v1"
    fc.append(f"[{last}]scale=out_color_matrix=bt709:out_range=tv,format=yuv420p[vout]")
    cmd += ["-filter_complex", ";".join(fc), "-map", "[vout]"]
    if o.audio:
        cmd += ["-i", o.audio, "-map", f"{4 if o.top else 3}:a", "-c:a", "aac", "-b:a", "192k"]
    cmd += ["-t", str(o.dur), "-r", str(o.fps), "-c:v", "libx264", "-preset", "veryfast", "-crf", "17",
            "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv", o.out]
    subprocess.run(cmd, check=True)
    print(f"저장: {o.out} ({o.dur}초, {o.fps}fps, 녹화 {tw}x{th} at {ox},{oy})")


if __name__ == "__main__":
    main()
