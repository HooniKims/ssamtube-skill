# 쌤튜브 (ssamtube-skill)

선생님을 위한 유튜브 소개 영상을 주제 하나로 끝까지 만드는 AI 에이전트 스킬입니다.

주제만 주면 조사, 기획 가이드 문서, 썸네일, 본편 캐릭터 연기, AI 내레이션, 실제 화면 녹화, 편집, 자막과 챕터, 업로드 준비까지 같은 순서로 진행합니다. Claude, Codex, Antigravity에서 같은 스킬 폴더를 그대로 씁니다.

> 후니킴 유튜브 채널의 「선생님을 위한 10분」 시리즈를 만들며 정한 규칙과, 실제로 막혔던 점과 해결을 담았습니다. 2026년 12월 GPT-6.3 Astra 소개 영상(9분 51초)을 이 흐름으로 만들었습니다.

## 이런 분께 맞습니다

- 새 AI 모델이나 도구를 선생님들께 소개하는 영상을 만들고 싶은 분
- 영상마다 같은 품질과 같은 스타일을 유지하고 싶은 분
- 기획부터 업로드까지 에이전트에게 맡기되, 공개와 비용처럼 중요한 결정은 직접 하고 싶은 분

## 무엇을 하나요

| 단계 | 하는 일 | 결과물 |
|---|---|---|
| 1. 주제 조사 | 공식 발표와 소개 페이지, 외부 측정 자료를 직접 읽고 새 기능, 성능 숫자, 약점을 모읍니다 | 출처가 달린 조사 메모 |
| 2. 기획 | 새 기능 전부, 시연 예시와 프롬프트, 장면 구성, 녹화 점검표를 한 문서로 씁니다 | 기획 가이드 문서 |
| 3. 스타일 | 채널 스타일에 맞춘 장면과 동작·구도가 다른 썸네일 시안 두 개 이상을 만듭니다 | 시안 PNG, 썸네일 |
| 4. 캐릭터 | 같은 기준 인형으로 썸네일을 만들고 본편은 등장할 때마다 연기를 새로 만듭니다 | 썸네일용 투명 PNG, 본편용 연속 프레임 또는 영상 |
| 5. 내레이션 | 대본을 다듬고, 영어 이름은 한국식 발음으로 적어 음성을 만든 뒤 받아쓰기로 확인합니다 | 장면별 음성 |
| 6. 시연과 녹화 | 가상 시연 자료를 만들고, 예시 프롬프트를 실행해 1배속으로 녹화합니다 | 녹화 원본 |
| 7. 편집 | 모션 그래픽과 녹화를 잇고 자막, 챕터, 제목, 설명을 만듭니다 | 10분 안팎 완성본 |
| 8. 업로드 | 사용자가 확인한 내용으로 올리고 공개 상태를 직접 확인합니다 | 영상 주소 |

본편과 썸네일은 사용자가 지정한 기준 인형 원본이나 채널 작업 폴더의 `channel-assets/robot-reference.png`를 참조합니다. 두 곳 모두에 없을 때만 처음 한 번 확인합니다. 원본은 사용자가 로컬에만 보관하며 공개 저장소에 포함하지 않습니다. [캐릭터 연출과 검수 방법](ssamtube-skill/references/02-channel-style.md#캐릭터)에 따라 직전 편과 몸짓을 비교하고 두 가지 크기로 줄여 확인합니다.

본편·썸네일·사용자에게 보여 줄 시안과 동작 시험의 캐릭터 원화는 반드시 **Nano Banana 3(3.0)**로 만듭니다. 매번 기준 인형 원본을 첨부해 장면별로 새로 생성하고 원본과 실제 영상 컷을 나란히 대조합니다. 지정 모델을 쓸 수 없으면 사유를 알리고 사용자 동의 없이 대체하지 않습니다.

본편에서는 대사와 상황, 감정, 대상에 따라 매번 손과 관절, 표정과 시선, 구도와 타이밍을 새로 연출합니다. 썸네일 예시나 정해진 동작을 돌려 쓰지 않습니다. 검증한 원화로 [부위별 애니메이션을 제작](ssamtube-skill/references/06-recording-editing.md#본편-연기-원본-만들기)하고 [음성에 맞춰 재생](ssamtube-skill/scripts/README.md#본편-연기-재생)합니다. 실습 녹화는 가리지 않습니다. 직전 등장과 다른 편을 비교하고 음성 포함 1배속으로 본편을 끝까지 검수한 뒤에 완성합니다.

## 주요 기능

- **같은 흐름, 같은 품질:** 주제가 바뀌어도 8단계와 규칙이 그대로 적용됩니다. 새 AI 모델 소개, 도구 사용법, 개념 설명 영상에 모두 맞춰 쓸 수 있습니다.
- **예시 고르는 기준:** 이전 모델로도 되는 쉬운 예시는 빼고, 공식 소개 페이지 수준의 예시만 고릅니다. 가게 홍보, 평가와 성적 관련 장면은 넣지 않습니다.
- **개인정보 보호:** 시연 자료는 모두 지어낸 데이터로 만들고, 녹화 화면에 계정과 대화 목록, 알림, 파일 경로가 찍히지 않게 점검표로 확인합니다.
- **자연스러운 한국어:** 공개 저장소 78개를 읽고 정리한 윤문 기준을 함께 넣었습니다. 대본, 자막, 화면 문구, 문서, 시연 프롬프트를 내보내기 전에 다듬습니다.
- **한국식 발음 내레이션:** 화면에는 공식 영어 표기를 쓰고, 음성에는 `퍼시스턴트 모드`처럼 한국식 발음을 넣습니다. 받아쓰기로 대본과 맞춰 보고 어색한 문장만 다시 만듭니다.
- **실습은 전부 실제 녹화:** 프롬프트 입력부터 결과 확인까지, 실습 장면은 모두 실제 앱이나 웹 화면을 녹화해 넣습니다. 이미지, 목업, 캡처로 대신하지 않습니다.
- **끊김 없는 화면 녹화:** 움직이는 결과물은 캡처를 넘기지 않고 연속 녹화를 그대로 넣습니다. 끊김을 찾는 스크립트도 들어 있습니다.
- **실전 교훈 30가지:** 서비스가 열리지 않을 때, 원격 조작이 끊길 때, 큰 파일을 옮기지 못할 때 등 실제로 막혔던 점과 해결을 정리했습니다.
- **바로 쓰는 스크립트 9개:** 썸네일, 배경 지우기, 음성 이어 붙이기, 자막·챕터, 받아쓰기 비교, 녹화 넣기, 끊김 확인, 모션 그래픽 엔진, 장면 틀.

## 폴더 구조

```
ssamtube-skill/                 저장소
├── README.md                   이 문서
├── LICENSE                     MIT
└── ssamtube-skill/             스킬 폴더(이 폴더를 설치합니다)
    ├── SKILL.md                진행 순서와 꼭 지킬 규칙
    ├── agents/openai.yaml      Codex 표시 이름(다른 에이전트는 무시)
    ├── agent-rules/            Codex, Antigravity에 늘 넣어 둘 짧은 규칙(선택)
    ├── references/             단계별 절차, 채널 스타일, 예시 고르기, 개인정보 점검표,
    │                           음성, 녹화와 편집, 업로드, 실전 교훈, 윤문 기준
    ├── templates/              기획 문서, 대본 JSON, 썸네일 설정, 제목·설명,
    │                           시연 폴더용 AGENTS.md, 업로드 요청문
    └── scripts/                썸네일, 배경 지우기, 음성, 자막, 녹화, 끊김 확인 도구
```

## 설치

먼저 저장소를 받습니다.

```bash
git clone https://github.com/HooniKims/ssamtube-skill.git
cd ssamtube-skill
```

세 에이전트 모두 안쪽의 `ssamtube-skill` 폴더를 스킬 폴더에 넣으면 됩니다. 폴더 이름은 바꾸지 마세요.

### Claude Code

```bash
# 모든 프로젝트에서 쓰기
mkdir -p ~/.claude/skills && cp -r ssamtube-skill ~/.claude/skills/

# 한 프로젝트에서만 쓰기(프로젝트 폴더에서)
mkdir -p .claude/skills && cp -r /경로/ssamtube-skill/ssamtube-skill .claude/skills/
```

### Claude 앱 (claude.ai, 데스크톱)

스킬 폴더만 zip으로 묶어 설정의 스킬 메뉴에서 올립니다.

```bash
zip -r ssamtube-skill.zip ssamtube-skill
```

### Codex (ChatGPT 앱의 Codex, Codex CLI)

```bash
mkdir -p ~/.agents/skills && cp -r ssamtube-skill ~/.agents/skills/
```

- 한 작업 폴더에서만 쓰려면 그 폴더의 `.agents/skills/`에 넣습니다.
- 늘 지킬 규칙을 함께 쓰려면 `ssamtube-skill/agent-rules/codex-AGENTS.md`를 작업 폴더에 `AGENTS.md`로 두거나 `~/.codex/AGENTS.md`에 이어 붙입니다. 이미 있는 `AGENTS.md`는 덮어쓰지 마세요.
- 직접 부르려면 요청에 `$ssamtube-skill`을 적습니다. 「유튜브 영상」, 「선생님을 위한 10분」 같은 말이 있으면 Codex가 스스로 고릅니다.

### Antigravity

```bash
# 모든 작업에서 쓰기
mkdir -p ~/.gemini/config/skills && cp -r ssamtube-skill ~/.gemini/config/skills/
```

- 한 작업 폴더에서만 쓰려면 그 폴더의 `.agents/skills/`에 넣습니다. 예전 버전 IDE는 `~/.gemini/antigravity/skills/`를 읽습니다.
- 늘 지킬 규칙을 함께 쓰려면 `ssamtube-skill/agent-rules/antigravity-rule.md`를 작업 폴더의 `.agents/rules/`나 `~/.gemini/config/rules/`에 넣습니다. `AGENTS.md`와 둘 중 하나만 두세요.

설치 위치는 2026년 12월 13일 각 공식 문서([Codex 스킬](https://learn.chatgpt.com/docs/build-skills), [Codex AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md), [Antigravity 스킬](https://antigravity.google/docs/skills), [Antigravity 규칙](https://antigravity.google/docs/rules))에서 확인했습니다. 버전이 바뀌면 달라질 수 있습니다.

## 사용 예시

에이전트에게 이렇게 말하면 됩니다.

```
(새 모델 이름) 소개 영상 만들어 줘
```

```
이 주제로 선생님을 위한 10분 영상 기획부터 해 줘: (도구 이름) 새 기능
```

```
에이전트가 뭔지 설명하는 영상을 만들어 줘. 기획 문서까지만 먼저 보여 줘
```

에이전트는 공개 게시, 기존 영상 삭제, 비용이 큰 생성, 권한을 넓히는 버튼 앞에서 멈추고 먼저 묻습니다.

## 준비물

| 무엇 | 왜 |
|---|---|
| Python 3, Pillow, numpy, ffmpeg | 스크립트 실행 |
| [Pretendard](https://github.com/orioncactus/pretendard) 글꼴 | 썸네일과 장면 글자(`FONT_DIR`로 지정) |
| 음성 생성 도구(예: ElevenLabs) | 내레이션 |
| Nano Banana 3 (`gemini-nano-banana-3`) | 캐릭터 원화 제작 전 모델과 예상 사용량·비용을 확인해 알리고 제작 내역 기록 |
| 화면 녹화 도구(예: Recordly) | 시연 녹화 |
| 시연할 AI 도구(예: ChatGPT 앱) | 예시 프롬프트 실행 |
| 넉넉한 저장 공간 | 녹화 원본과 결과물 |

없는 도구가 있으면 에이전트가 그 단계를 알려 주고 할 수 있는 단계부터 진행합니다.

## 내 채널에 맞게 고치기

이 스킬은 후니킴 채널(크림색 배경, 진녹색 제목, 노란 형광펜, 점토풍 로봇)에 맞춰져 있습니다. 다른 채널에서 쓰려면 아래를 고치세요.

- `references/02-channel-style.md`: 색, 글꼴, 장면 틀, 썸네일 배치
- `scripts/make_thumbnail.py`, `scripts/motion_engine.py`: 색 값
- `SKILL.md`, `agent-rules/`: 채널 이름

## 출처와 라이선스

- 이 저장소는 [MIT 라이선스](LICENSE)를 따릅니다.
- 윤문 기준(`references/korean-polish/`)은 GitHub에 공개된 한국어 윤문 스킬들을 읽고 규칙 문장과 예문을 새로 쓴 것입니다. 참고한 저장소와 각 라이선스는 [sources.md](ssamtube-skill/references/korean-polish/sources.md)에 적었습니다. 라이선스 파일이 없거나 사용을 제한한 저장소의 문장과 예문은 옮기지 않았습니다.
- Pretendard 글꼴과 각 서비스(ElevenLabs, Gemini, ChatGPT, Recordly)는 이 저장소에 들어 있지 않으며 각자의 약관을 따릅니다.
- 제품 이름은 각 회사의 상표입니다.
