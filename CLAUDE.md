# Claude Code 워크샵 스타터

강의 실습용 Claude Code 워크샵 스타터 프로젝트입니다.

## 프로젝트 목적

이 프로젝트를 fork하여 Claude Code 웹에서 바로 자동화 바이브 코딩을 시작할 수 있습니다.

## mmk CLI

mmk (Magic Meal Kits)는 YouTube 자막 추출, 메타데이터 조회 등을 지원하는 CLI 도구입니다.

**중요: 현재 토큰은 YouTube 전용입니다. `mmk youtube` 명령어만 사용하세요.**
`mmk notion`, `mmk paymint` 등 다른 명령어는 권한이 없어 실패합니다 (403 insufficient_scope).

### 설정

```bash
export MMK_SERVER="https://magic-meal-kits-r7fpfharja-uw.a.run.app"
export MMK_TOKEN="<강사가 제공한 토큰>"
```

### 사용 가능한 명령어

```bash
# YouTube 자막 추출
mmk youtube transcript <youtube-url>
mmk youtube transcript <youtube-url> --format json
mmk youtube transcript <youtube-url> --format srt

# YouTube 메타데이터 조회
mmk youtube metadata <youtube-url>

# YouTube 영상 타입 확인 (일반 영상 vs Short)
mmk youtube videotype <youtube-url>
```

### 사용 불가 명령어 (토큰 권한 없음)

- `mmk notion ...` — 사용 불가
- `mmk paymint ...` — 사용 불가
- `mmk threads ...` — 사용 불가

## 한국 증시 유튜브 모니터링 시스템

### 개요

한국 증시 관련 유튜브 채널(삼프로TV, 슈카월드, 한국경제TV)에서 새 영상을 자동 감지하고, 시황 브리핑/종목 분석/경제 뉴스 관련 영상만 필터링하여 AI 요약 → Slack 알림 → Notion 저장을 수행합니다.

### 사용 가능한 커맨드

- `/monitor` — 메인 모니터링 실행 (새 영상 감지 → 요약 → Slack + Notion)
- `/setup-notion-db` — Notion 데이터베이스 초기 생성 (최초 1회)
- `/summarize-video <youtube-url>` — 단일 영상 자막 추출 및 요약

### 자동 스케줄링

```
/loop 1h /monitor
```
위 명령으로 1시간마다 자동 모니터링을 실행합니다.

### 프로젝트 구조

- `config/channels.json` — 모니터링 대상 채널 + 필터 키워드 설정
- `scripts/fetch_new_videos.py` — YouTube RSS 피드 파싱 + 새 영상 감지
- `scripts/mark_processed.py` — 처리 완료 영상 ID 기록
- `data/processed_videos.json` — 처리 완료 영상 상태 저장
- `.claude/commands/monitor.md` — 메인 모니터링 커맨드
- `.claude/commands/setup-notion-db.md` — Notion DB 생성 커맨드
- `.claude/commands/summarize-video.md` — 영상 요약 커맨드

### 외부 연동

- **Slack**: MCP 도구 (`slack_send_message`, `slack_search_channels`) 사용
- **Notion**: MCP 도구 (`notion-create-pages`, `notion-create-database`, `notion-search`) 사용
- **YouTube**: mmk CLI (`mmk youtube transcript/metadata`) + RSS 피드 사용

## 세션 시작 시

세션이 시작되면 `.claude/scripts/check-env.sh` 스크립트가 자동 실행되어 환경 정보를 출력합니다:
- 호스트명, OS, CPU, 메모리, 디스크
- Git, Python, Node, mmk 버전
- 원격 환경 여부
