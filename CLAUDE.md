# CLAUDE.md — epic7-rta 작업 계약

이 저장소는 **에픽세븐 실레나 밴픽 도우미**입니다. 이 파일은 같은 앱을 두 주체(클로드 코드와 피클)가
동시에 고치지 않도록 역할과 규칙을 못 박아 둡니다. 앱이나 로직을 고치기 전에 이 문서를 먼저 읽으세요.

**v4.45 부터는 페이지를 열지 않아도 됩니다**(v4.46 에서 추천 카드의 보유·검색어·자리 적합 정보까지 붙였습니다). 4절의 통로로 상태를 읽고 넣으면, 화면에 떠 있는
페이지가 3초 안에 그 입력을 반영해 보드·초상화·추천을 다시 그리고, 앱이 계산한 추천 결과를
`live/out.json` 에 되돌려 씁니다(클릭 없이 양방향).

## 1. 저장소

- 라이브: <https://hologramer-vlsi.github.io/epic7-rta/>
- 소스: **`index.html` 단일 파일** (CSS·JS·데이터가 전부 인라인)
- 데이터 블록 **16종**이 `<script id="…" type="application/json">` 으로 인라인:
  `meta-data` · `daily-data` · `skill-data` · `full-counter` · `skill-prof` · `skill-ko` ·
  `formation-data` · `equip-data` · `player-data` · `patch-data` · `order-data` · `opp-preplan` ·
  `match-data` · `match-db` · `recent-data` · `recent-db`
- `build.json`: 앱이 폴링하는 버전 표지(6·7절)
- `data/heroes.json`: 영웅 392명의 **코드·이름·속성·역할 + 검색어(`search`·`searchShort`·`aliases`)·기본 보유(`owned`)** 목록(v4.46). `index.html` 의 `meta-data`
  에서 만들며, `index.html`(특히 `meta-data`)을 고친 뒤 다시 돌립니다:
  `python3 tools/build_heroes_json.py`
- `data/changelog.json`: **버전별 변경 내역**(`entries[]` — v·seq·built·kind·summary·details·issues). 🔄 업데이트 배지가 읽어 '이번에 바뀐 것'을 보여 주고,
  클로드 코드도 같은 파일로 무엇이 바뀌었는지 파악합니다(8절).
- 현재 버전: **v4.49** — 이 문서의 버전 표기는 배포할 때 함께 고칩니다.

## 2. 역할 분담

> **2026-12-10 사용자 지시** — "클로드 코드에게는 보완만 해달라는 피드백만 부탁해달라 했어
> 앞으로는 네가 패배 보고 보고 네가 전처럼 판단해서 보완해줘".
> 즉 클로드 코드는 **관찰·수집·보고**까지이고, **원인 판정과 수정 방향 제안은 하지 않습니다 —
> 판단은 앱 주인(피클, 그리고 최종적으로 최병준 님)이 합니다.**

- **클로드 코드 = 인게임 관찰 · 전투 · 결과 수집·보고.**
  게임 화면에서 밴픽과 전투를 수행하고, 진 판은 5절 형식으로 `loss-report` 이슈를 올립니다.
  "보완해 달라"는 피드백도 이슈로만 남깁니다(무엇이 어떻게 달랐는지 사실 중심).
  **원인 분석·수정안 제안·코드 수정은 하지 않습니다.** `index.html`은 **고치지 않습니다.**
- **피클(최병준 님의 비서 AI) = 원인 판정 · 밴픽 추천 로직 · 앱 파일 · 배포.**
  `loss-report`를 읽고 **원인을 판정해** 태깅하고, `index.html`의 추천 로직·UI를 고쳐
  `build.json`을 올려 배포하며, 패치·회귀 테스트를 합니다.
- 데이터 자동 갱신(매일 23:00)은 피클 쪽 스케줄 작업이 `meta-data`·`recent-db`·`daily-data`를 채웁니다.

## 3. 금지 사항

- **`index.html`의 추천 로직을 클로드 코드가 직접 수정해 push 하지 마세요.**
  (`fireGrade` · `fireComp` · `postBanEstOf` · `scorePick` · `deckDraft` · `compMatchup` · `blendPostBan` 등)
- **원인 판정·수정 방향 제안도 하지 마세요**(2026-12-10 지시). 클로드 코드는 본 것만 적습니다 —
  어느 단계에서 무엇이 1순위였는지, 무엇을 골랐는지, 게임에서 무슨 일이 있었는지.
- `deep-study` / `sim-study` 학습 블록 부활 금지 — v4.4x 단일 1열 버전이 확정 상태입니다.
- v5.x 3갈래 비교 UI 부활 금지.
- **인게임 자동 조작·매크로 코드 추가 금지** — 약관 위반·계정 정지 위험. 이 앱은 브라우저에서 도는
  밴픽 도우미일 뿐입니다.
- 데이터 블록 16종은 자동 갱신 스크립트만 만집니다(손으로 덮어쓰지 않습니다).
- `live/` 아래는 **앱이 읽는 입력(`state.json`)과 앱이 쓰는 출력(`out.json`)뿐**입니다. `drafts/`(판 기록)는
  앱이 저장할 때만 씁니다.

## 4. 클릭 없이 읽고 쓰기 (v4.45)

### 4.1 읽기 — 페이지를 열지 않아도 되는 것

| 무엇 | 어디 | 내용 |
|---|---|---|
| 버전 | `https://hologramer-vlsi.github.io/epic7-rta/build.json` | `{"v":"4.45","seq":6,"kind":"logic",…}` |
| 영웅 목록 | `…/epic7-rta/data/heroes.json` | 392명 `code`·`name`·`element(Ko)`·`job(Ko)`·`role`·`tags` + `search`·`searchShort`·`aliases`·`searchAmbiguous`·`owned`(기본값) + `byName`(이름→코드) |
| 변경 내역 | `…/epic7-rta/data/changelog.json` | 버전별 `summary`·`details`·`issues` — 8절 |
| 이번 판 결과 | `epic7-rta-logs` 저장소의 **`live/out.json`** | 앱이 적용한 입력 + 이 단계 추천 1~5순위 + 3초 브리핑 (4.4) |
| 화면 그대로 | 같은 탭의 `window.E7.getState()` | 아래 4.2 |

```bash
# 저장소 밖에서도 읽을 수 있다 (비공개 저장소 — 토큰 필요)
gh api repos/hologramer-VLSI/epic7-rta/contents/live/out.json \
  -H "Accept: application/vnd.github.raw"
```

`live/out.json` 예 (값은 예시):

```json
{
 "seq": 12,
 "appVersion": "4.45",
 "publishedAt": "2026-12-09T16:52:03+09:00",
 "mode": "second",
 "state": {"seq": 12, "updatedAt": "…", "mode": "second",
           "prebans": {"my": ["리제트", "천칭의 주인"], "opp": ["헤카테"]},
           "bans": {"my": [], "opp": []},
           "myPicks": ["제뉴아", null, null, null, null],
           "oppPicks": ["카웨릭", null, null, null, null], "note": "1픽 제뉴아"},
 "board": {"mode": "second", "step": {"t": "pick", "side": "opp", "index": 1, "slot": 2, "order": 6,
           "label": "상대 2픽"}, "myPicks": [{"code": "c1055", "name": "제뉴아"}, null, null, null, null],
           "oppPicks": [{"code": "c1073", "name": "카웨릭"}, null, null, null, null], "…": "…"},
 "step": {"t": "pick", "side": "opp", "index": 1, "slot": 2, "order": 6, "label": "상대 2픽"},
 "recKind": "oppPick",
 "recLabel": "상대가 노릴 픽",
 "recs": [
  {"rank": 1, "hero": "노토스", "code": "c2181", "score": 41.6,
   "winrate": 55.4, "sample": 85, "basis": "실전 생존픽 승률 55.4% · 픽률 9.0%"},
  {"rank": 2, "hero": "리제트", "code": "c2186", "score": 33.9, "winrate": 65.1, "sample": 42,
   "basis": "…"}
 ],
 "brief": ["배치: 전열 라스 / 후열 디에네", "오프닝: …", "소울번: …", "킬 순서: …", "주의·금기: …"]
}
```

- `recs` 는 **지금 화면이 보여 주는 그 차례의 추천**(픽·프리밴·밴·상대 예상 전부)입니다.
  `score` 는 화면 점수, `winrate`/`sample` 은 그 카드의 실전 승률·표본, `basis` 는 카드에 뜬 근거 첫 줄입니다.
- `brief` 는 밴픽이 3:3 이상 찼을 때만 채워집니다(그 전에는 빈 배열).

### 4.2 쓰기 (a) — 같은 브라우저·같은 탭이면 `window.E7`

페이지에 붙은 자동화(같은 탭의 콘솔, 브라우저 확장, 페이지를 조종하는 도구)는 이 창구를 씁니다.
영웅은 **코드(`c2181`)와 이름(`노토스`) 둘 다** 받습니다.

```js
E7.getState()                         // {mode, step, myPicks, oppPicks, prebans, bans, seq, sync, …} (code+name)
E7.setPick('my', 1, '카웨릭')          // side 'my'|'opp', slot 1~5(1부터), hero 코드|이름
E7.clearPick('my', 1)
E7.setPreban('my', 1, '리제트')        // slot 1~2. hero 에 null 을 주면 그 칸을 비운다
E7.setBan('my', '카웨릭')              // side 'my' = 내 최종 밴(상대 픽에서), 'opp' = 상대가 밴한 내 픽
E7.applyState({mode:'second', prebans:{my:['리제트'], opp:['헤카테']},
               myPicks:['제뉴아',null,null,null,null], oppPicks:['카웨릭'], bans:{my:null,opp:null}})
E7.reset()                            // 판 비우기(선픽/후픽·영웅함 설정은 유지)
E7.onChange(function(s){ … })          // 상태가 바뀔 때마다 호출, 반환값은 해지 함수
E7.heroes                             // {c2181:'노토스', …}
E7.heroCode('노토스')                  // 'c2181'
```

- 결과는 `{ok:true, state}` 또는 `{ok:false, error}`. **못 찾는 영웅·중복 픽·3픽 밴가드 밴 같은
  잘못된 입력은 상태를 바꾸지 않고 `{ok:false, error}` 만 돌려줍니다.**
- 쓰기는 화면이 쓰는 경로(`snapshot → slotSet → save → renderAll`)를 그대로 타므로, 호출하면
  보드 칸·초상화·배지·추천이 **손으로 누른 것과 똑같이** 갱신됩니다. 별도 경로로 상태만 바꾸지 마세요.

### 4.3 쓰기 (b) — 다른 프로세스(페이지 밖)면 `live/state.json`

페이지가 떠 있지 않거나 다른 프로그램이면 비공개 저장소 `hologramer-VLSI/epic7-rta-logs` 의
**`live/state.json`** 에 씁니다. 페이지는 이 파일을 **3초마다**(화면이 보일 때만, `ETag` 로 바뀐 게
없으면 본문을 받지 않음) 확인하고, **`seq` 가 지난번보다 클 때만** 적용합니다.

```json
{"seq": 13,
 "updatedAt": "2026-12-09T16:51:40+09:00",
 "mode": "second",
 "prebans": {"my": ["리제트", "천칭의 주인"], "opp": ["헤카테"]},
 "bans": {"my": [], "opp": []},
 "myPicks": ["제뉴아", null, null, null, null],
 "oppPicks": ["카웨릭", null, null, null, null],
 "note": "1픽 제뉴아 — 클로드 코드"}
```

- `mode`: `"first"`(선픽) / `"second"`(후픽)
- 픽·프리밴·밴은 **이름과 코드 둘 다** 됩니다. `null`/`""` 은 빈 칸.
- **`seq` 는 반드시 올려야 합니다**(같거나 작으면 무시 — 되돌림 방지). 지금 파일의 `seq` 를 읽어 +1:

```bash
REPO=hologramer-VLSI/epic7-rta-logs
P=live/state.json
CUR=$(gh api repos/$REPO/contents/$P -H "Accept: application/vnd.github.raw" 2>/dev/null || echo '{"seq":0}')
SHA=$(gh api repos/$REPO/contents/$P --jq .sha 2>/dev/null || echo '')
SEQ=$(( $(echo "$CUR" | jq -r '.seq // 0') + 1 ))

cat > /tmp/state.json <<JSON
{"seq": $SEQ, "updatedAt": "$(date -u +%Y-%m-%dT%H:%M:%SZ)", "mode": "second",
 "prebans": {"my": ["리제트", "천칭의 주인"], "opp": ["헤카테"]},
 "bans": {"my": [], "opp": []},
 "myPicks": ["제뉴아", null, null, null, null],
 "oppPicks": ["카웨릭", null, null, null, null],
 "note": "1픽 제뉴아 — 클로드 코드"}
JSON

ARGS=( -f message="live state seq $SEQ" -f content="$(base64 -w0 /tmp/state.json)" )
[ -n "$SHA" ] && ARGS+=( -f sha="$SHA" )
gh api -X PUT repos/$REPO/contents/$P "${ARGS[@]}"
```

- 페이지 쪽 조건: 주소에 **`?sync=1`** 이 붙어 있거나, 헤더의 **🤖 자동 입력** 토글이 켜져 있으면
  (선택은 `localStorage['e7rta.sync.on']` 에 기억) 위 파일을 폴링합니다.
- 반영되면 헤더에 **`🤖 클로드 코드 입력 반영 16:52:03`** 배지가 뜹니다.
- **사용자가 손으로 픽을 바꾸면 자동 입력이 저절로 꺼집니다**(원격 상태가 손 조작을 덮어쓰지 않게).
  다시 켜려면 헤더의 🤖 토글을 누르면 됩니다.
- GitHub 토큰이 없으면 이 기능은 조용히 꺼지고 토글에 `토큰 필요` 만 표시됩니다(앱은 그대로 동작).

### 4.4 되쓰기 — 앱이 계산한 결과는 `live/out.json`

자동 입력이 켜진 채 `live/state.json` 을 적용하면, 앱이 **그 상태 기준으로 추천을 계산해**
`live/out.json` 에 되돌려 씁니다(상태가 바뀐 뒤 1.5초 디바운스로 **1회만**, 같은 상태는 반복 PUT 하지 않음).
그래서 클로드 코드는 페이지를 열지 않고도 "내 픽/상대 픽 + 이 단계 추천 1~5순위"를 읽습니다.

```
① live/state.json PUT (seq +1)
        ↓  3초 안
② 페이지가 반영·렌더 (보드·초상화·추천, 헤더 🤖 배지)
        ↓  1.5초 디바운스, seq 증가분만
③ live/out.json PUT → 클로드 코드가 읽는다 (recs[0].hero = 1순위, basis = 근거 한 줄)
```

## 5. 패배 보고 (label: `loss-report`)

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

## 6. 업데이트 받는 방법

- `https://hologramer-vlsi.github.io/epic7-rta/build.json` →
  `{"v":"4.45","seq":6,"built":"2026-12-09T17:02:00+09:00","kind":"logic","notes":"한 줄 요약"}`
- 앱은 **열 때 · 5분마다 · 탭 복귀 시** 이 파일을 확인하고, `v`가 내장 `APP_VERSION`과 다르면 헤더에
  점멸하는 `🔄 업데이트` 배지를 띄웁니다. 배지를 누르면 `?v=<타임스탬프>`로 캐시 없이 새로고침됩니다.
- 배지를 누를 수 없는 자동화는 같은 일을 직접 하면 됩니다:
  `location.href = location.pathname + '?v=' + Date.now()`
- `kind` 구분: **`"data"`** = 데이터만 갱신(추천 로직 동일, 배지 점멸 없음) · **`"logic"`** = 추천 로직 변경(배지 점멸)
- 앱은 자동화·검증용으로 `window.__RTA_BUILD = {current, remote}` 와
  `window.__RTA_TRACE` (진행 중인 판 · 저장된 최근 20판 · `makeIssue`/`bodyOf`) 를 노출합니다.
  읽기용이며, 이 값을 바꿔서 배포하지 마세요.
- v4.45 부터 읽기·쓰기는 **`window.E7`**(4.2) 과 **`live/state.json`·`live/out.json`**(4.3·4.4) 을 쓰세요.

## 7. 버전 규칙

- **로직 변경**: `build.json`의 `v` 증가 + `seq` +1 + `kind:"logic"` + `notes` 한 줄 필수.
  `index.html`의 `<title>`, 헤더 `vtag`, 기록 저장 `version` 도 같은 번호로 맞춥니다.
- **야간 데이터 갱신(매일 23:00)**: `v` 유지, `kind:"data"`, `built`만 갱신.
- 배포는 항상 `index.html` + `build.json`을 같은 커밋으로 올리고,
  `downloads/epic7_rta_draft_assistant.html`(사용자 로컬 사본)도 같은 내용으로 맞춥니다.
- `index.html` 의 `meta-data`(영웅 표)가 바뀌면 `python3 tools/build_heroes_json.py` 로
  `data/heroes.json` 도 같이 갱신합니다.
- 배포 후 확인: 라이브 HTTP 200 · `vtag` · md5 3자 일치(`work/`·`downloads/`·라이브).

## 8. 업데이트 확인 절차 (v4.46)

배포가 나가면 페이지는 5분마다(그리고 열 때·탭 복귀 때) `build.json` 을 확인해 `🔄 업데이트` 배지를 띄웁니다.
**클로드 코드는 배지를 누를 수 없으므로 같은 순서를 직접 밟습니다.**

1. **버전·seq** — `build.json`
   ```bash
   curl -s https://hologramer-vlsi.github.io/epic7-rta/build.json
   # {"v":"4.46","seq":7,"built":"2026-12-09T17:45:00+09:00","kind":"logic","notes":"…"}
   ```
   `seq` 가 지난번보다 커졌으면 새 배포입니다(`kind:"data"` 는 데이터만 갱신 — 추천 로직 동일).
2. **무엇이 바뀌었는지** — `data/changelog.json` 의 `entries[0]`(최신) 을 읽습니다.
   ```bash
   curl -s https://hologramer-vlsi.github.io/epic7-rta/data/changelog.json \
     | jq '.entries[0] | {v, seq, built, kind, summary, details, issues}'
   ```
   `details` 가 이번 변경 목록, `issues` 는 관련 GitHub 이슈 번호입니다.
3. **새로고침(필요하면)** — 페이지를 조종할 수 있으면 캐시버스터를 붙입니다.
   ```js
   location.href = location.pathname + '?v=' + Date.now();   // ?sync=1 등 기존 파라미터는 보존
   ```
   🤖 자동 입력·보드 상태는 `localStorage` 에 있어 새로고침해도 유지됩니다.
4. **확인** — `window.__RTA_BUILD = {current, remote}` 로 내장 버전과 원격 버전을 비교합니다.
   `current` 가 새 `v` 와 같아지면 반영 완료입니다.

사람이 보는 같은 내용은 헤더의 `🔄 업데이트` 배지를 누르면 열리는 패널입니다(버전·시각·details·이슈 링크·[지금 새로고침]).
**배포할 때**: `data/changelog.json` 의 `entries` 맨 앞에 새 항목(`v`·`seq`·`built`·`kind`·`summary`·`details`·`issues`)을 넣고 `updatedAt` 을 고칩니다.

### 8.1 추천 카드에 실리는 정보 (v4.46) — `live/out.json`

`recs[]` 각 항목: `rank`·`hero`·`code`·`score`·`winrate`·`sample`·`basis` 에 더해

| 필드 | 뜻 |
|---|---|
| `owned` | 내 보유 여부(`false` 면 게임 영웅함에서 안 나올 수 있음) |
| `search` | 게임 검색창에 넣을 **이름 원형** |
| `searchShort` | 마지막 어절(짧은 검색어) — `searchAmbiguous:true` 면 다른 영웅과 겹치므로 `search` 로 |
| `aliases` | 검색 변형(공백 제거·별칭) |
| `slotFit` | `{share, ownShare, rank, bestSlot, bestShare, n, tot, wrong}` — 이 자리 실전 비중 |
| `gated` | `true` 면 '이 자리에 쓰지 않는 카드'라 1순위 자격 게이트로 내려간 카드(`scoreBeforeGate` 참고) |

최상위: `ownedTop`(보유 카드 중 최고 순위 — 미보유 1순위 대신 바로 집을 카드), `missingTop`, `gated`.
`board.uncertain` 은 `live/state.json` 에 `"uncertain":[{"slot":"상대 2픽","note":"인식 불확실"}]` 처럼 넣으면 그대로 되돌아옵니다.
