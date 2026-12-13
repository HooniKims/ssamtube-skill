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

`templates/thumbnail.json`을 시안별로 복사한다. `font_dir`, `card_image`(실제 결과물), `character`(이번 동작의 투명 PNG), `out` 경로는 JSON 파일 기준이다. 기준 인형 원본은 캐릭터를 만들 때 참조한다.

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
