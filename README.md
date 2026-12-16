# 매튜의 큐브몬 빌더즈 🎮

아빠가 매튜의 생일을 위해 만든 **복셀 3D 모험 게임**입니다.
블록으로 된 섬에서 나무·돌·수정을 캐고, 야생 큐브몬과 친구가 되고, 나만의 비밀기지를 짓습니다.

여기에 **Google Gemini AI**를 연결하면 세 가지가 살아납니다.

| AI 기능 | 설명 |
| --- | --- |
| 🗣 파트너의 실시간 대사 | 지금 체력·가방·퀘스트·지역을 읽고 그때그때 새 대사를 지어 줍니다 |
| 📜 마을 할아버지의 무한 부탁 | 매튜의 기록을 보고 매번 다른 서브 퀘스트를 만들어 줍니다 |
| 💌 생일 편지와 칭호 | 실제 플레이 기록(캔 횟수, 잡은 친구, 지은 기지)으로 편지와 칭호를 씁니다 |

**키가 없거나 인터넷이 없어도 게임은 그대로 재미있습니다.** AI가 꺼져 있으면 게임에 준비된 기본 대사·기본 부탁·기본 편지로 자연스럽게 이어집니다.

---

## 1. 바로 플레이하기

- 게임은 `index.html` **한 파일**입니다. 이미지·음악은 같은 폴더의 `cover.jpg`, `bgm-world.mp3`, `bgm-battle.mp3` 를 씁니다.
- 조작
  - 왼쪽 아래 동그라미(조이스틱)를 끌어서 이동
  - 오른쪽 아래 큰 버튼: 앞칸의 나무·바위·수정 채집/채굴, 야생 큐브몬과 배틀, 할아버지와 대화
  - 오른쪽 위 🔊: 배경음악·효과음 켜기/끄기, **AI**: Gemini 키 설정
  - 오른쪽 사이드: 도감 · 제작 · 가방 · 퀘스트
- 진행 상황은 이 기기의 브라우저 저장소에 자동으로 저장됩니다(`mcb1/...` 7개 항목).

> 소리는 휴대폰 정책 때문에 **화면을 처음 한 번 터치한 뒤** 재생됩니다. 인트로의 `사운드 켜짐` 버튼이나 `모험 시작`을 누르면 시작됩니다.

---

## 2. 무료 Gemini API 키 만들기 (2분)

1. <https://aistudio.google.com/apikey> 에 접속해 구글 계정으로 로그인합니다.
2. **Create API key** 를 누르고 프로젝트를 하나 고릅니다.
3. 만들어진 키(`AIza...`)를 복사합니다.
4. 게임 화면 오른쪽 위 **AI** 버튼 → 입력창에 붙여넣기 → **저장** → **연결 테스트**.

- 키는 **그 브라우저의 localStorage에만** 저장되고, 코드나 이 저장소에는 절대 들어가지 않습니다.
- 무료 등급도 충분합니다. 게임은 파트너 대사를 12초에 한 번만 요청하고, 결과를 캐시해 두었다가 재사용합니다.
- 무료 한도를 넘기면 잠깐 기본 대사로 돌아갔다가, 시간이 지나면 다시 AI로 돌아옵니다.

---

## 3. 로컬에서 실행하기 (내 컴퓨터에서 테스트)

### 방법 A — 파이썬만 있으면 바로 (설치 없음)

```bash
cd matthew-cubemon-builders
cp .env.example .env          # 열어서 GEMINI_API_KEY=AIza... 채우기 (선택)
python3 server.py             # http://localhost:8000
```

`.env`에 키를 넣으면 브라우저에 키를 입력하지 않아도 AI가 켜집니다(키는 서버에서만 사용).

### 방법 B — Vercel CLI (Vercel과 똑같은 환경)

```bash
npm i -g vercel
cp .env.example .env.local    # GEMINI_API_KEY 채우기
vercel dev                     # http://localhost:3000
```

### Claude Code(또는 다른 AI 코딩 도구)로 이어서 고칠 때

```bash
git clone https://github.com/lmc0591/matthew-cubemon-builders.git
cd matthew-cubemon-builders
claude      # "index.html 게임에 ○○ 기능을 추가해 줘" 처럼 요청
```

게임 로직은 `index.html` 안의 `<script>` 한 덩어리에 들어 있습니다.
(`S` = 게임 상태, `SP` = 큐브몬 종족, `QUESTS` = 메인 퀘스트, `AI` = Gemini 연동, `SND` = 사운드)

---

## 4. Vercel로 배포하기 (1분 · 링크만 보내면 AI까지 바로)

키를 서버에 숨겨 두고 싶을 때 이 방법을 쓰세요. 매튜에게는 주소만 보내면 됩니다.

1. <https://vercel.com> 로그인 → **Add New… → Project → Import Git Repository** 에서 이 저장소 선택
2. Framework Preset: **Other** (빌드 명령 없음, 정적 파일 그대로 배포)
3. **Environment Variables** 에 추가
   - Name: `GEMINI_API_KEY`
   - Value: `AIza...` (2번에서 만든 키)
4. **Deploy** → 나온 주소(예: `https://matthew-cubemon-builders.vercel.app`)를 매튜에게 보내기

게임은 첫 화면에서 `vercel.json` 이 붙이는 `X-MCB-AI: server` 헤더를 확인해 **AI 서버가 있다는 것을 자동으로 알아챕니다.** (키를 화면에 넣을 필요 없음)

> 키를 바꾸려면 Vercel → Settings → Environment Variables 에서 수정하고 Redeploy 하면 됩니다.

---

## 5. GitHub Pages로 배포하기 (게임만, AI는 화면에서 키 입력)

1. 저장소 → **Settings → Pages**
2. Source: **Deploy from a branch** → Branch: `main` / Folder: `/(root)` → **Save**
3. 1~2분 뒤 `https://lmc0591.github.io/matthew-cubemon-builders/` 가 열립니다.

GitHub Pages는 정적 호스팅이라 `api/gemini.js`(서버 함수)는 실행되지 않습니다.
이 주소에서 AI를 쓰려면 게임 화면의 **AI** 버튼에서 키를 한 번 넣으면 됩니다(브라우저에만 저장).

---

## 6. 폴더 구조

```
matthew-cubemon-builders/
├─ index.html          게임 전체 (HTML + CSS + JS, 외부 라이브러리 0개)
├─ cover.jpg           인트로 일러스트
├─ bgm-world.mp3       모험 배경음악 (루프)
├─ bgm-battle.mp3      배틀 배경음악 (루프)
├─ api/
│  └─ gemini.js        Vercel 서버 함수 (키를 숨기고 Gemini 호출)
├─ server.py           로컬 실행 서버 (파이썬 표준 라이브러리만)
├─ vercel.json         Vercel 설정 (X-MCB-AI 헤더, 함수 시간 제한)
├─ package.json
├─ .env.example        환경변수 예시 (복사해서 .env 로)
└─ .gitignore          .env 등 비밀 파일 제외
```

### AI 연동 방식 두 가지

| 방식 | 키 위치 | 되는 곳 |
| --- | --- | --- |
| 서버 프록시 | Vercel 환경변수 `GEMINI_API_KEY` | Vercel 배포 (키가 브라우저에 노출되지 않음) |
| 브라우저 직접 호출 | 게임 안 AI 설정 → localStorage | GitHub Pages, 파일로 열기 등 정적 호스팅 |

게임은 **① 서버 프록시 → ② 브라우저 키 → ③ 기본 대사** 순서로 시도하고, 어느 단계에서 실패해도 조용히 다음 단계로 넘어갑니다.

---

## 7. 보안 주의 (꼭 읽어 주세요)

- `.env`, `.env.local` 은 `.gitignore` 에 들어 있습니다. **키가 들어 있는 파일은 절대 커밋하지 마세요.**
- 키를 코드, 스크린샷, 이슈, 블로그에 그대로 올리지 마세요. 올라갔다면 <https://aistudio.google.com/apikey> 에서 즉시 삭제하고 새로 발급하세요.
- 공개 저장소라도 이 게임에는 개인정보(주소·전화번호·학교 등)가 들어 있지 않습니다. 넣지 마세요.
- `api/gemini.js` 는 같은 사이트에서 온 요청만 처리하도록 해 두었습니다.

---

## 8. 크레딧

만든 사람: **아빠** (매튜의 생일을 위해) · 음악·일러스트: AI 생성 · 엔진: 순수 HTML5 Canvas (외부 라이브러리 없음) · AI: Google Gemini 2.5 Flash

사랑한다, 매튜야. 올해도 많이 웃고, 맘껏 만들고, 하고 싶은 건 끝까지 해 보자.
