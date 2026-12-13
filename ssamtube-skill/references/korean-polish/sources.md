# 한국어 윤문 스킬 출처 목록

2026-12-13 기준. GitHub 저장소 검색으로 찾은 한국어 윤문, 교정, AI 티 제거 스킬이다. 저장소 이름 앞부분이 만든 이의 GitHub 계정이다. 라이선스는 저장소의 LICENSE 파일을 기준으로 적었다.

- 찾아서 내려받은 저장소: 79개
- 본문을 읽은 저장소: 78개
- 내려받지 못한 저장소: 1개
- 이름만 확인하고 읽지 않은 저장소: 21개
- 요청받은 이름 가운데 찾지 못한 것: 5개

저장소마다 읽은 내용을 정리한 전문은 `research/batch1.md`부터 `research/batch8.md`에 있다. 그 파일들은 읽으면서 적은 메모라서 확인이 덜 된 내용이 섞여 있다. 기준으로 쓸 때는 `guide.md`를 본다.

## 읽는 방법

모든 저장소는 읽기만 했다. 설치하지 않았고, 저장소에 든 스크립트도 실행하지 않았다. 문서가 무엇을 실행하라거나 어디로 보내라고 한 것은 따르지 않고 맨 아래에 적었다.

`guide.md`의 규칙 문장과 예문은 새로 썼다. 라이선스 파일이 없는 저장소와 사용을 제한한 저장소에서는 문장과 예문을 옮기지 않았다.

## 1. 직접 읽은 핵심 저장소 8개

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| epoko77-ai/im-not-ai | MIT | AI 티를 A부터 J까지 열 갈래로 나누고 심각도를 매겨 고치는 스킬. 다른 저장소가 가장 많이 가져다 쓴 원본 | 말의 세기 보존, 몰릴 때만 고치기, 빼기만 하기, 고친 양 경고, 연결어미 뒤 쉼표 |
| NomaDamas/k-skill | MIT | 생활 도구 140여 개 묶음. 그 안에 윤문, 맞춤법 검사, 글자 수 세기 스킬이 있다 | 서식만 문제면 서식만 고치기, 잘못 잡기 쉬운 것 목록, 글자 수는 세어서 말하기 |
| amondnet/yoonmoon | MIT | 진단, 교정, 번역투, AI 티, 말투 바꾸기를 차례로 돌리는 플러그인 | 절차의 순서, 맞춤법 분류, 매체별 말투, 지나친 삭제 금지 |
| leeandev/stop-slop-ko | MIT | 개조식과 서술형을 갈라서 보는 AI 티 제거 스킬 | 개조식 명사형 끝맺음은 정상, 서술형 버릇 여덟 가지, 블로그 상투구 |
| JellyBrick/korean-prose-skill | Apache-2.0 | 화면 문구는 해요체, 문서는 습니다체로 정해 둔 말투 규칙 | 지시어 대신 이름, 주체 지어내지 않기, 소리 내어 읽기 |
| byungjunjang/slop-rewrite | MIT | 새 사실을 만들지 않는 것을 맨 위 규칙으로 둔 다시 쓰기 스킬 | 접속부사 삭제 시험, 대조 공식 판정, 평가어를 수치로 |
| revfactory/showreel | MIT | 영상을 만드는 스킬. 내레이션 분량, 화면 글자, 음성 합성용 발음 표기 규칙이 있다 | 분량 참고값, 화면 표기와 읽을 소리 구분, 한 화면 메시지 하나 |
| Koomook/claude-skill-youtube-kr-subtitle | 파일 없음 | 영어 자막을 번역해 영상에 입히는 작업 흐름 | 윤문 규칙이 거의 없어 참고만 했다 |

## 2. 요약해서 읽은 저장소 62개

### 묶음 1

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| DaleSeo/korean-skills | MIT | 윤문, 문법 검사, 문체 안내 세 스킬. 쉼표 사용을 잰 논문 수치를 근거로 든다 | 연결어미 뒤 쉼표. 띄어쓰기를 일부러 흩뜨리는 처방은 쓰지 않음 |
| devswha/patina | MIT | 한국어, 영어, 중국어, 일본어의 AI 글 버릇을 찾아 고치는 도구 | 낚시성 도입 아홉 가지 |
| IsaacEryn/humanizer-ko | MIT | 영어 원본(blader/humanizer)을 한국어에 맞게 다시 짠 스킬. 말로 읽는 대본 규칙이 있다 | 대본의 구어 끝말을 쓸 자리, 같은 끝말 네 문장 |
| JangHyun-bin/korean-report-skills | Apache-2.0 | 기술 보고서와 사업 보고서의 문체 규약 | 요지 먼저, 은유 판정, 작업 경위 빼기 |
| hjongc/humanizer-kr | MIT | 쓰는 사람의 문체를 분석해 그 문체로 고치는 스킬 | 가능 표현을 단정으로 바꾸지 않기 |
| dotoridot/korean-humanizer | MIT | AI 티 제거 스킬과 내용까지 고치는 스킬 두 가지 | 말하는 글을 `~다`체로 바꾸지 않기 |
| monologg/humanizer-kr | MIT | AI 글 버릇 38가지를 고치는 스킬 | 감정을 끼워 넣는 처방과 지어낸 예시는 쓰지 않음 |
| choconyam/humanizer-ko | MIT | 영어 원본의 한국어 지역화 | 작은 말 보존, 낱말만 바꾸는 것은 수정이 아님 |
| nathankim0/humanize-korean | MIT | im-not-ai, yoonmoon, im-ai-copyeditor를 하나로 합친 스킬 | 무엇이 보이고 무엇을 누르는지 직접 쓰기 |

### 묶음 2

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| sangrokjung/claude-forge | MIT | 설정 묶음 안의 윤문 스킬. im-not-ai와 분류가 같다 | 새로 반영한 것 없음 |
| sj-park-kr/urimal-dapge | MIT | im-not-ai 파생. 누가 하는지를 드러내는 규칙을 더했다 | 단계마다 행위자 드러내기 |
| xxentioo/beard | MIT | 말수 적은 편집자 캐릭터로 고치는 윤문 스킬 | 이유를 댈 수 없으면 고치지 않기 |
| truth0530/yoonmoon-skill | MIT | 화면 문구, 안내문, 팝업, 설명서용 규칙 | 사실은 `~됩니다`, 지시는 `~하세요` |
| fivestar1103/ko-ste | MIT(예시 일부는 공공누리와 CC BY-SA) | 기술 문서를 쉽게 쓰는 규칙. 사람 글과 모델 글을 재서 근거로 삼는다 | 한 단계 동작 하나, 같은 대상 같은 이름, 조건을 앞에 |
| keenkim1202/saramchae | MIT | 영어 원본에서 갈라 나온 한국어 문서용 스킬 | 말투 통일, 목록과 문단 가르기 |
| seulkikaang/writing-deslop | 파일 없음(README에는 MIT) | 극적으로 꾸민 글 형식 열한 가지를 잡는다 | 형식의 종류만 참고. 예문은 옮기지 않음 |
| Rneayan/korean-writing-skills | MIT(일부 스킬은 Apache-2.0) | 여러 공개 스킬을 고쳐 묶은 여덟 가지 | 세 번 읽기, 사용법 글 규칙 |
| soom-kang/write-me | MIT | 쓰기, 윤문, 검토를 하는 스킬 | 허용 표기는 통일만, 꾸며서 사람인 척하지 않기 |

### 묶음 3

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| kdhchgo-bit/korean-yunmun | MIT | 네 저장소의 규칙을 한 파일로 합친 스킬 | 대조 표현과 가운뎃점을 0회로 강제하는 처방은 쓰지 않음 |
| jelitz/dadeumi-korean-writing | MIT(일부 BSD-3) | 쓰기 전에 짜임부터 잡게 하는 스킬 | 짜임 먼저, 번호 목록과 표는 그대로 |
| pjw81226/natural-korean | MIT | 만든 이가 직접 고친 사례를 모은 번역투 교정 스킬 | 변수 뒤 조사 피하기. 고유어 동사를 피하는 규칙은 쓰지 않음 |
| Lainholic/verbal-tic | MIT | 스킬이 아니라 상투 표현 점검 도구 | 유튜브 제목 상투구 |
| onam2518/slop-check-korean | MIT | 영어권 스킬 열 개를 합치고 한국어 참조 문서를 새로 쓴 것 | 가운뎃점이 신문에서 정상으로 쓰인다는 실측 |
| mitmirsein/clear-korean-writer | MIT | 번역 원고의 AI 티 제거. im-not-ai 초기판과 짜임이 같다 | 완곡 표현을 단정으로 바꾸는 처방은 쓰지 않음 |
| AItoolPot/korean-ai-cliche-editor | MIT | 상투 수사와 내용 되풀이를 고치는 스킬. 영상 대본 규칙이 있다 | 장면마다 주장 하나, 확정 뒤 한 번 윤문, 썸네일 과장 문구 |
| kekmodel/humanizer-ko | MIT | im-not-ai에서 근거가 확인된 항목만 추린 파생 | 고친 양은 신호로만, 사람 글 흔적 |
| dante01yoon/humanizer-korean | MIT | 초안과 말로 읽는 대본의 마지막 편집 스킬 | 숫자 표기 보호, 하나뿐인 결론은 남기기 |

### 묶음 4

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| obov/korean-writing-editor | MIT | 쓰고, 진단하고, 고치고, 평가하는 편집자 스킬 | 격식을 올리지 않기, 약어 첫 등장 풀이 |
| lsy041015/korean-humanizer | 파일 없음 | 글쓰기 열 가지 원칙을 네 단계로 돌린다 | 방향만 참고. 문장은 옮기지 않음 |
| uscaidev/gov-docs-kr | 파일 없음 | 공공기관 보고서와 보도자료용 스킬 | 방향만 참고. 문장은 옮기지 않음 |
| itssosunny/im-not-strange-ai | MIT | im-not-ai 옛 판에 규칙 일곱 개를 얹은 것 | 새로 반영한 것 없음 |
| yeomin4242/humanize-sepia | MIT | 자기소개서, 메일, 보고서를 사실과 말투를 지키며 고친다 | 원래 말투 우선, 지시는 짧고 직접 |
| UniverseMaker/Yunmoon-Prose | MIT | 산문 윤문. 코드가 진단하고 보존을 확인한다 | 낱말만 바꾸는 것은 수정이 아님 |
| UniverseMaker/Yunmoon-Structured | MIT | 보고서, 슬라이드, 개조식, 화면 문구 윤문 | 화면 문구는 명사형, 제목은 이름표처럼 |
| dillettante/k-humanizer | 자체 라이선스(동의 없이 사용 불가) | 뜻과 글쓴이 목소리를 지키는 윤문 | 읽기만 하고 기준에는 쓰지 않음 |
| rollin711/humanize-korean-skill | MIT | im-not-ai에 실무 보고서와 교육자료 규칙을 더한 것 | 화면 문구의 숫자 표기, 명사형 끝맺음 |

### 묶음 5

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| Atipico1/super-humanizer | MIT | 사람 글 34편과 모델 초안 102편을 비교해 기준을 뽑았다 | 줄표는 지나칠 때만 문제라는 관찰 |
| parkjui92/paper-proofread | MIT | 원고를 나눠 차례로 보는 교정교열 스킬 | 자주 틀리는 표기, 허용 띄어쓰기 |
| trina-app/community-humanizer | MIT | 커뮤니티 단골이 쓴 것처럼 새로 쓰는 스킬 | 할 말 하나만, 일부러 낸 오타는 효과 없음 |
| evergreentree97/K-Humanizer | MIT | 한국 고객에게 보낼 글의 번역과 현지화 지침 | 없던 인과를 잇지 않기, 용어 첫 등장 풀이 |
| qkrehgk1-wq/korean-claude-skills | MIT | 직장인용 스킬 일곱 가지 | 카드 한 칸에 한 문장 |
| cm8908/natural-korean-writing | 파일 없음 | 다섯 절로 된 글쓰기 규칙 | 방향만 참고. 문장은 옮기지 않음 |
| nyjin/humanizer-ko | 파일 없음(README에는 MIT) | 문서, 문단, 문장 세 층으로 보는 교정 스킬 | 화면 두 줄은 쉰 자쯤이라는 참고값 |
| Yoon-robin/claude-humanizer | MIT | 광고 문구와 화면 문구를 다듬는 스킬. 실험 결과를 같이 싣는다 | 말투 섞지 않기, 제목 규칙, 줄이면서 숫자 지키기 |
| Jeon0976/tech-doc-kr | MIT | 기술 문서의 번역투와 기계 생성 신호를 걷어낸다 | 직역 은유 목록, 키보드로 칠 수 없는 글자 |

### 묶음 6

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| lionandthelab/korean-humanizer | MIT | 대본, 내레이션, 광고 문구, 화면 문구를 처음부터 다시 쓴다 | 낭독 속도 참고값, 들으면 다른 뜻이 되는 말, 열고 닫는 말 |
| jmseo1204/korean-humanizer | MIT | k-skill 윤문에 사용자 피드백 기준을 얹은 것 | 쉽게 쓴다고 조건을 지우지 않기 |
| sistinafibel/korean-writing-skills | MIT | fluent-korean에 조항을 더한 문장 지침 | 문장을 잇는 쪽의 근거 |
| guk1987/korean-writing-skill | 파일 없음 | 쓰고, 고치고, 평가하는 작법 스킬 | 방향만 참고. 문장은 옮기지 않음 |
| Burntgogi/kar-plain | MIT | 주제를 알맞은 형식으로 설명하게 하는 스킬 | 자막 하나에 한 문장 |
| CreatoonForge/korean-writing-reviewer | MIT | 교정, 문체 개선, 구조 정리를 하는 스킬 | 내레이션과 자막과 대사가 겹치지 않게 |
| yw-7777/korean-humanizer-pro | MIT | 번역투와 리듬을 도구로 재고 원문과 대조한다 | 새로 반영한 것 없음 |
| Nahyun-Park/maltu | MIT | 글이 놓인 상황에 맞는 말투로 고치는 스킬 | 슬라이드는 눈으로, 대본은 귀로. 기호 풀기, 분량 유지 |
| claudianus/toss-ux-writing-skill | MIT | 공개된 UX 글쓰기 안내를 패턴으로 정리한 것 | 버튼은 행동 이름, 오류는 원인과 다음 행동 |

### 묶음 7

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| Squirbie/im-not-ai-codex | MIT | im-not-ai 옛 판을 다른 도구용으로 옮긴 것 | 새로 반영한 것 없음 |
| dongsukjang26/natural-korean-skills-for-research | MIT | 연구자용 한국어 문체 스킬 | 조사는 읽는 소리의 받침에 맞추기 |
| leedonwoo2827-ship-it/korean-humanizer-polish-only | 파일 없음 | 단행본 원고의 고칠 곳을 표로 만들어 주는 도구 | 방향만 참고 |
| chsh2657-a11y/claude-skills-kr | MIT | 주간 보고, 리뷰 답글, 윤문 세 스킬 | 실제로 채팅창에 치는 말. 예시의 지어낸 숫자는 쓰지 않음 |
| Sunlitkoreakorea/korean-humanizer | MIT | 공개 스킬 네 개를 합치고 말하는 글의 예외를 정리했다 | 말하는 글에서 예고와 인사가 하는 구실, 같은 이름 쓰기 |
| N-lifescience/korean-humanize | MIT | im-not-ai에 화면 가독성 규칙을 얹은 것 | 어절 가운데서 줄 바꾸지 않기, 상태 보존 |
| mimirlog/gongmoon | MIT | 공문서와 공공언어 교정 스킬 | 한 번 듣고 알아듣게, 쉬운 말 |
| imakerjun/humanizer-skill-creator | 파일 없음 | 한 사람 전용 퇴고 스킬을 만드는 절차 | 화자의 입버릇은 지키기 |

## 3. 다른 스킬이 원본으로 드는 저장소 8개

| 저장소 | 라이선스 | 한 줄 특징 | 기준에 반영한 것 |
|---|---|---|---|
| snflkd/fluent-korean | MIT | 처음부터 뜻이 분명한 한국어를 쓰게 하는 출력 지침 | 군말은 빼되 누가 무엇을 하는지는 채우기 |
| mimirlog/matchum | MIT(문장 부호 규정 전문은 제외) | 맞춤법, 띄어쓰기, 문장 부호만 다루고 고친 곳마다 조항을 댄다 | 오류와 통일과 권장 가르기, 자주 틀리는 표기 |
| HarryJhin/korean-writing | MIT | 금지 목록 대신 다섯 단계로 판정한다 | 바른 피동은 건드리지 않기, 굳은 표현은 두기 |
| Turtle-Hwan/im-ai-copyeditor | MIT | 문장 단위 첨삭 스킬 다섯 가지 | 제목 자리는 명사로 끝내기, `적`과 `것` 줄이기 |
| bakunakim/typoder-korean-editor | MIT | 누가 쓴 글인지에 따라 고치는 폭을 달리하는 편집 스킬 | 맺음말 판정, 한 번 있던 일을 넓히지 않기, 대사 규칙 |
| H13m0n/screenwriting-skills-ko | MIT | 대본 작법 검토 여섯 가지 | 구간을 빼면 무엇이 이해되지 않는가 |
| Nanako0129/sepia | MIT | 영어와 중국어 중심의 AI 티 제거. 한국어 규칙은 없다 | 삭제 시험과 되돌림 시험 |
| finalsoul1/korean-dev-writing | MIT | 개발자 글 다듬기. 자기 답변 3,023개를 세어 버릇을 찾았다 | 손동작에 빗댄 동사, 쉽게 쓴다는 것의 뜻, 남의 말을 단정으로 바꾸지 않기 |

## 4. 읽지 못한 것

**내려받지 못한 저장소**

- beamonic/no-ai-slop-ko: 검색에는 나오지만 열리지 않았다. 비공개이거나 지워진 것으로 보인다.

**내려받았지만 따로 읽지 않은 저장소**

- dotoricode/korean-humanizer: dotoridot/korean-humanizer와 파일이 전부 같아서 한 번만 읽었다.

**검색에서 이름만 확인한 저장소**

sk01020432947-oss/sermon-writing-doc-skills, goodmorninghope-khs/writing-loop, KangRyun/jasoseo-plugin, kuseumkkrkkr/KR-humanizer, 5throck/Humanize, jhchoi0309/im-poet, Gaeduck-0908/im-not-ai-kiro, needsbuilder/im-not-ai-hermes, yazzang-homelab/im-not-ai-pe, npced16/im-not-ai-web, TaewoooPark/personal-humanizer-maker, ptec07/humanize-korean, nococn/korean-humanizer, bytecakelake/hermes-korean-writing-skills, sungchul02/korean-writing, yundaldal/korean-official-doc, origamistudiokr-droid/codex-korean-bimun-editor-skill, siamakerlab/korean-blog-editor-skill, rp0927/korean-prose-editor, Pandoll-AI/style-clone-skill, bree-kim0873/article-review-skill

im-not-ai를 다른 도구용으로 옮긴 것과 설교문, 자기소개서, 시처럼 영상 작업과 거리가 먼 것이 대부분이라 뒤로 미뤘다.

**요청받은 이름 가운데 찾지 못한 것**

- omd-kr-writer, yd-writer-kr: 같은 이름의 저장소가 검색되지 않았다.
- jooys의 humanize-korean: 그 계정의 저장소로는 찾지 못했다.
- korean-editor: 같은 이름의 저장소가 없었다. 이름이 비슷한 typoder-korean-editor와 korean-writing-editor는 읽었다.
- humanize-korean-ai-text: 그 이름은 없었다. 같은 검색에서 나온 korean-humanizer-pro와 maltu를 읽었다.

**저장소 안에서 읽지 않은 부분**

- 스크립트와 테스트 코드, 영어와 중국어와 일본어용 문서, 변경 기록은 대부분 읽지 않았다.
- 국립국어원 자료처럼 저장소가 밖의 문서를 가리키는 곳은 따라가지 않았다.

## 5. 라이선스에서 조심할 것

- dillettante/k-humanizer는 미리 글로 동의를 받지 않으면 쓰거나 복제할 수 없다고 적혀 있다. 읽기만 하고 기준에는 넣지 않았다.
- 라이선스 파일이 없는 저장소는 9개다. writing-deslop, korean-humanizer(lsy041015), gov-docs-kr, natural-korean-writing, humanizer-ko(nyjin), korean-writing-skill(guk1987), korean-humanizer-polish-only, humanizer-skill-creator, claude-skill-youtube-kr-subtitle. 생각의 방향만 참고하고 문장과 예문은 옮기지 않았다.
- gov-docs-kr은 쓰기 전에 별표를 누르는 것을 이용 조건으로 적어 두었다. 누르지 않았고 내용도 옮기지 않았다.
- ko-ste의 예시 쌍 가운데 일부는 MIT가 아니라 공공누리와 CC BY-SA다. 그 예시는 옮기지 않았다.
- matchum의 문장 부호 규정 전문은 정부 고시라서 MIT 대상이 아니다. 규정의 내용만 참고했다.
- 이 기준을 계정 스킬로 저장해 혼자 쓰는 데는 걸리는 것이 없다. 기준 문서를 밖에 공개하려면 이 목록을 같이 싣는 편이 좋다.

## 6. 문서에 들어 있던 지시

읽은 문서는 자료로만 다뤘다. 아래는 문서가 하라고 했지만 따르지 않은 것이다.

- 설치 명령: 거의 모든 저장소의 README에 플러그인이나 패키지를 설치하라는 명령이 있었다.
- 지침 내려받기: k-skill의 윤문 스킬은 쓰기 전에 명령을 실행해 최신 지침을 받아 오라고 한다.
- 글을 밖으로 보내기: korean-prose-skill은 글을 외부 모델에 보내 초고를 받으라고 한다. slop-check-korean과 k-skill의 맞춤법 스킬은 글을 외부 맞춤법 검사기로 보낸다. community-humanizer는 커뮤니티 사이트에 요청을 보낸다. tech-doc-kr과 matchum은 웹에서 규정을 찾으라고 한다.
- 스크립트 실행: stop-slop-ko, im-ai-copyeditor, matchum, typoder-korean-editor, korean-dev-writing, showreel 등이 점검 스크립트나 다른 도구를 실행하라고 한다.
- 설정 바꾸기: stop-slop-ko와 korean-humanizer(dotoridot)는 설정 파일에 훅을 넣으라고 한다. korean-writing(HarryJhin)은 대화가 시작될 때마다 규칙을 끼워 넣는 훅을 쓴다.
- 파일 저장: humanizer-kr(hjongc)은 확인 없이 홈 폴더에 글 샘플을 저장한다.
- 홍보: gov-docs-kr은 별표와 연락을 요청하고, patina는 결과물에 별표 안내 문구를 붙이라고 한다. claude-skills-kr은 유료 전자책 링크를 싣는다.
- 내려받기: claude-skill-youtube-kr-subtitle은 영상 내려받기 도구를 설치하고 실행하라고 한다.
- 다른 지시: fluent-korean은 자기 README를 모델에 읽혀 설치법을 설명하게 하라고 권하고, 본문을 요약하지 말라고 적어 두었다.

## 7. 검색한 방법

GitHub 저장소 검색에 서른 가지쯤의 검색어를 넣었다. `한국어 윤문`, `윤문 claude`, `AI 티 제거`, `번역투 skill`, `humanize korean`, `korean writing skill`, `한국어 교정 스킬`과 알려진 저장소 이름들이다. 검색어에 사용자 이름이나 계정 정보는 넣지 않았다.
