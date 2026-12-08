# CLAUDE.md — epic7-rta 작업 계약

이 저장소는 **에픽세븐 실레나 밴픽 도우미**입니다. 이 파일은 같은 앱을 두 주체(클로드 코드와 피클)가
동시에 고치지 않도록 역할과 규칙을 못 박아 둡니다. 앱이나 로직을 고치기 전에 이 문서를 먼저 읽으세요.

## 1. 저장소

- 라이브: <https://hologramer-vlsi.github.io/epic7-rta/>
- 소스: **`index.html` 단일 파일** (CSS·JS·데이터가 전부 인라인)
- 데이터 블록 **16종**이 `<script id="…" type="application/json">` 으로 인라인:
  `meta-data` · `daily-data` · `skill-data` · `full-counter` · `skill-prof` · `skill-ko` ·
  `formation-data` · `equip-data` · `player-data` · `patch-data` · `order-data` · `opp-preplan` ·
  `match-data` · `match-db` · `recent-data` · `recent-db`
- `build.json`: 앱이 폴링하는 버전 표지(아래 5·6절)
- 현재 버전: **v4.43** — 이 문서의 버전 표기는 배포할 때 함께 고칩니다.

## 2. 역할 분담

- **클로드 코드 = 인게임 관찰 · 전투 · 결과 수집.**
  게임 화면에서 밴픽과 전투를 수행하고, 진 판은 아래 4절 형식으로 `loss-report` 이슈를 올립니다.
  `index.html`은 **고치지 않습니다.**
- **피클(최병준 님의 비서 AI) = 밴픽 추천 로직 · 앱 파일 · 배포.**
  `index.html`의 추천 로직과 UI를 고치고, `build.json`을 올려 배포하며, 이슈를 분석해 원인을 태깅하고
  패치·회귀 테스트를 합니다.
- 데이터 자동 갱신(매일 23:00)은 피클 쪽 스케줄 작업이 `meta-data`·`recent-db`·`daily-data`를 채웁니다.

## 3. 금지 사항

- **`index.html`의 추천 로직을 클로드 코드가 직접 수정해 push 하지 마세요.**
  (`fireGrade` · `fireComp` · `postBanEstOf` · `scorePick` · `compMatchup` · `blendPostBan` 등)
  로직 제안은 `loss-report` 이슈 본문이나 코멘트로만 남깁니다.
- `deep-study` / `sim-study` 학습 블록 부활 금지 — v4.4x 단일 1열 버전이 확정 상태입니다.
- v5.x 3갈래 비교 UI 부활 금지.
- **인게임 자동 조작·매크로 코드 추가 금지** — 약관 위반·계정 정지 위험. 이 앱은 브라우저에서 도는
  밴픽 도우미일 뿐입니다.
- 데이터 블록 16종은 자동 갱신 스크립트만 만집니다(손으로 덮어쓰지 않습니다).

## 4. 패배 보고 (label: `loss-report`)

```bash
gh issue create -R hologramer-VLSI/epic7-rta --label loss-report \
  --title "[LOSS] 2026-12-09 01:32 · v4.42 · 선픽 · 신월의 루나·파도의 균열 엘비라·하르세티" \
  --body-file trace.json
```

- 제목: `[LOSS] <날짜시각> · v<x.yz> · <선픽|후픽> · <상대 대표 조합 요약>`
- 라벨은 반드시 **`loss-report`** — 피클의 감시 작업이 이 라벨만 읽습니다.
- 본문: 사람이 읽는 요약 + 아래 JSON. **앱의 `📤 패배 보고 → 패배 보내기` 버튼이 만드는 것과 같은 형식**입니다.

```json
{
  "matchId": "m1234abcd",
  "startedAt": "2026-12-08T14:40:12.000Z",
  "appVersion": "4.42",
  "mode": "first|second",
  "prebans": ["리안나 루시엘라", "하르세티", "리제트", "천칭의 주인"],
  "bans": ["디에네", "세실리아"],
  "myPicks": ["세실리아", "유피네", "후미르", "디에네", "빌트레드"],
  "oppPicks": ["에스텔", "율하", "클로에", "라스", "헤카테"],
  "steps": [
    {
      "pick": 1,
      "oppSeen": 0,
      "recommended": [
        {"hero": "리안나 루시엘라", "rank": 1, "winrate": 52.1, "sample": 1203, "postBan": null}
      ],
      "chosen": "세실리아",
      "chosenRank": 4,
      "diverged": true,
      "top1": "리안나 루시엘라"
    }
  ],
  "result": "loss",
  "memo": "5픽 직후 디에네 밴 맞고 무너짐"
}
```

- `mode`: `"first"`(선픽) / `"second"`(후픽)
- `steps[].recommended[]`: 그 픽 차례에 앱이 화면에 낸 추천. `winrate`는 최근 실전 승률(%), `sample`은
  픽 표본, `postBan`은 최종 밴 이후 4:4 예상 승률(5픽에서만 계산됨, 없으면 `null`)
- `result`: 진 판이므로 `"loss"`
- 본문이 URL 길이 때문에 8KB를 넘으면 `steps`는 1순위만 남기고, 전체 로그는 앱이 클립보드에 복사합니다.

## 5. 업데이트 받는 방법

- `https://hologramer-vlsi.github.io/epic7-rta/build.json` →
  `{"v":"4.43","seq":3,"built":"2026-12-09T01:53:00+09:00","kind":"logic","notes":"한 줄 요약"}`
- 앱은 **열 때 · 5분마다 · 탭 복귀 시** 이 파일을 확인하고, `v`가 내장 `APP_VERSION`과 다르면 헤더에
  점멸하는 `🔄 업데이트` 배지를 띄웁니다. 배지를 누르면 `?v=<타임스탬프>`로 캐시 없이 새로고침됩니다.
- 배지를 누를 수 없는 자동화는 같은 일을 직접 하면 됩니다:
  `location.href = location.pathname + '?v=' + Date.now()`
- `kind` 구분: **`"data"`** = 데이터만 갱신(추천 로직 동일, 배지 점멸 없음) · **`"logic"`** = 추천 로직 변경(배지 점멸)
- 앱은 자동화·검증용으로 `window.__RTA_BUILD = {current, remote}` 와
  `window.__RTA_TRACE` (진행 중인 판 · 저장된 최근 20판 · `makeIssue`/`bodyOf`) 를 노출합니다.
  읽기용이며, 이 값을 바꿔서 배포하지 마세요.

## 6. 버전 규칙

- **로직 변경**: `build.json`의 `v` 증가 + `seq` +1 + `kind:"logic"` + `notes` 한 줄 필수.
  `index.html`의 `<title>`, 헤더 `vtag`, 기록 저장 `version` 도 같은 번호로 맞춥니다.
- **야간 데이터 갱신(매일 23:00)**: `v` 유지, `kind:"data"`, `built`만 갱신.
- 배포는 항상 `index.html` + `build.json`을 같은 커밋으로 올리고,
  `downloads/epic7_rta_draft_assistant.html`(사용자 로컬 사본)도 같은 내용으로 맞춥니다.
- 배포 후 확인: 라이브 HTTP 200 · `vtag` · md5 3자 일치(`work/`·`downloads/`·라이브).
