# 스크립트

모두 Python 3 표준 라이브러리와 Pillow, numpy, ffmpeg만 쓴다. 인터넷에 접속하거나 파일을 밖으로 보내지 않는다. 출력 경로에만 쓴다.

| 파일 | 하는 일 | 예 |
|---|---|---|
| `make_thumbnail.py` | 설정 JSON으로 채널 썸네일(1280×720) 만들기 | `python3 make_thumbnail.py ../templates/thumbnail.json` |
| `cutout_bg.py` | 캐릭터 그림의 단색 배경을 지워 투명 PNG로 | `python3 cutout_bg.py robot.png robot_t.png preview.png` |
| `assemble_narration.py` | 장면별·문장별 음성에 쉼을 넣어 이어 붙이고 시각표 만들기 | `python3 assemble_narration.py script.json narration/ build/` |
| `build_subs.py` | 대본과 시각표로 자막 SRT, 챕터, 대본 문서 만들기 | `python3 build_subs.py script.json build/timing.json final/` |
| `check_transcript.py` | 받아쓰기 결과를 대본과 문장별로 비교 | `python3 check_transcript.py script.json transcripts.json` |
| `overlay_recording.py` | 녹화 구간을 장면 배경의 카드 자리에 1배속으로 넣기 | `python3 overlay_recording.py --bg bg.png --rec rec.mp4 --start 54.5 --dur 12 --crop 0,114,1920,916 --slot 230,116,1460,824 --out clip.mp4` |
| `freeze_report.py` | 영상에서 멈춘(같은 프레임이 이어진) 구간 찾기 | `python3 freeze_report.py final.mp4 --from 260 --to 330` |
| `motion_engine.py` | PIL로 프레임을 그려 ffmpeg로 넘기는 모션 그래픽 엔진 | `FONT_DIR=... python3 내장면.py` |
| `scene_templates.py` | 채널 장면 틀(크림 개념형, 남색 화면형)과 자막 그림, 시험 출력 | `FONT_DIR=... python3 scene_templates.py demo out/ robot.png shot.png` |

준비

```
python3 -m pip install pillow numpy   # 없을 때만
# 글꼴: npm pack pretendard 뒤 압축을 풀고 package/dist/public/static 폴더를 FONT_DIR로
```

작업 순서에서 쓰는 곳

1. 시안: `scene_templates.py demo`, `make_thumbnail.py`
2. 캐릭터: `cutout_bg.py`
3. 음성: `assemble_narration.py` → `check_transcript.py`
4. 편집: `motion_engine.py`·`scene_templates.py`로 장면, `overlay_recording.py`로 녹화 넣기
5. 마무리: `build_subs.py`, `freeze_report.py`

## 썸네일에서 카드와 로봇 배치하기

`templates/thumbnail.json`을 시안별로 복사한다. `font_dir`, `card_image`(실제 결과물), `character`(이번 동작의 투명 PNG), `out` 경로는 JSON 파일 기준이다. 캐릭터 원화는 매번 기준 인형 원본을 첨부해 Nano Banana 3로 새로 만든다.

예를 들어 로봇이 카드 뒤에서 고개를 내밀게 하려면 아래 항목을 바꿔 프로젝트의 `design/thumbnail-b.json`으로 저장한다. 스킬 폴더 경로를 `SKILL_DIR`에 지정한 뒤 프로젝트 폴더에서 `python3 "$SKILL_DIR/scripts/make_thumbnail.py" design/thumbnail-b.json`을 실행한다. 카드와 로봇의 비율에 맞춰 여백을 조절한다.

```json
{
  "out": "thumbnail-b.png",
  "card_width": 320,
  "card_rotate": 4,
  "card_right": 140,
  "card_top": 315,
  "character_height": 490,
  "character_right": 24,
  "character_bottom": 146,
  "character_behind_card": true
}
```

- 길이는 최종 1280×720 기준 픽셀이다. 카드 너비와 로봇 높이를 바꿔도 각각 원래 비율을 유지한다. `card_rotate`는 반시계 방향이 양수인 각도(도)다.
- `card_right`와 `card_top`은 회전한 카드 영역의 오른쪽과 위쪽 여백이다. 흰 테두리까지 포함하고 그림자는 뺀다. `character_right`와 `character_bottom`은 투명 여백까지 포함한 PNG의 오른쪽과 아래쪽 여백이다.
- `character_behind_card`가 `true`이면 로봇 전체가 카드 뒤에 온다. 생략하거나 `false`이면 앞에 온다. 모든 배치 항목을 생략하면 기존 위치와 크기를 유지한다.
- 출력 후 [썸네일 검수 기준](../references/02-channel-style.md#나란히-놓고-고른다)에 따라 잘림과 겹침을 확인한다.

## 본편 연기 재생

`scene_templates.py demo`에 넘긴 캐릭터 PNG는 정지 시안에만 표시한다. 영상에는 [검증한 Nano Banana 3 원화로 제작한 연속 프레임](../references/06-recording-editing.md#본편-연기-원본-만들기)이 필요하다. `ActorSequence`는 동작을 만들거나 선택하지 않는다. 매 컷 독립적으로 제작한 투명 프레임을 음성 시각에 맞춰 원래 속도로 한 번 재생한다.

기본 대본은 그대로 둔다. 이번 회차의 `narration/script.json`에서 실제 연기가 있는 `concept` 장면에만 `lines`와 같은 수준으로 `actor`를 추가한다. 아래 숫자는 연결 시험용이다. 동작과 타이밍은 매번 새로 정한다.

```json
{
  "actor": {
    "frames": "design/acting/s01", "count": 30, "fps": 30,
    "line": 0, "offset": 0.6, "contact_frame": 12,
    "anchor": [240, 470], "at": [1500, 890]
  }
}
```

- `frames`는 회차 폴더 기준 경로다. 같은 크기의 투명 RGBA PNG를 `0000.png`부터 원본 `count`장만 넣는다. 원본 `fps`는 출력 FPS 이하의 양의 정수로 지정한다.
- `build/timing.json`에서 해당 장면의 `sents[line]` 시작에 `offset`초를 더한 시각을 `contact_frame`에 맞춘다. 문장과 프레임은 0부터 센다. 이름과 관계없이 손의 접촉, 시선 전환 등 아무 순간이나 첫 프레임부터 마지막까지 선택할 수 있다. 예컨대 문장 시작이 0.55초면 1.15초에 12번이 보인다. 선택 항목 `hold`는 마지막에 유지할 추가 초이며 기본값은 0이다. 시작 틱에 원본 재생 시간과 유지 시간을 합산한 종료 시각을 한 번만 반올림하고 마지막 원본은 최소 한 프레임 표시한다. 재생 구간 밖에서는 아무것도 그리지 않는다.
- `anchor`는 원본에서 고정할 바닥이나 좌석의 픽셀 좌표, `at`은 출력에서 그 점을 둘 좌표다. 캔버스를 매번 같은 곳에 놓으므로 지지점과 손의 접촉은 원본에서 맞춰야 한다.
- 장면 밖으로 잘리는 시간·위치, 실습 장면, 누락된 프레임, 크기·투명도 오류를 거부한다. 투명 여백을 제외한 크기와 가시 픽셀이 서로 다른 프레임이 최소 세 장 필요하다. 이는 정지 그림과 통째 정수 이동을 걸러내는 최소 검사다. 포즈 교체, 회전·확대, 배경 효과, 연기 반복이나 실제 접촉은 자동 판정할 수 없다. [본편 연기 검수](../references/06-recording-editing.md#본편-연기-검수)를 별도로 한다.

회차 폴더에서 `SKILL_DIR`을 스킬 폴더로, `FONT_DIR`을 Pretendard 폴더로 지정한 뒤 실행한다. `actor`가 있는 첫 장면만 무음으로 출력하는 시험이다. 본편에서는 장면마다 한 번 초기화하고 장면 함수에서 `actor.draw(fr, t)`를 호출한다. `t`는 장면 시작부터 경과한 초다. 음성은 편집 단계에서 합친다.

```sh
PYTHONPATH="$SKILL_DIR/scripts" FONT_DIR="$FONT_DIR" python3 - <<'PY'
import json
from pathlib import Path
from motion_engine import Video
from scene_templates import ActorSequence, bg_cream

script = json.loads(Path("narration/script.json").read_text(encoding="utf-8"))
timings = json.loads(Path("build/timing.json").read_text(encoding="utf-8"))
scene = next(s for s in script["scenes"] if "actor" in s)
timing = timings["scenes"][scene["id"]]
actor = ActorSequence(scene, timing, root=".")
bg = bg_cream(scene["title"])
video = Video("build/acting-preview.mp4")
try:
    video.scene(actor.draw, timing["dur"], bg)
finally:
    video.close()
if video.p.returncode:
    raise RuntimeError("ffmpeg 출력 실패")
PY
```

재생과 오류 처리는 저장소 루트에서 `python3 -B -m unittest discover -s ssamtube-skill/scripts -p 'test_actor_sequence.py'`로 시험한다. 시험에는 Pillow와 numpy가 필요하다.
