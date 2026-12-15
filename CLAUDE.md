# CLAUDE.md — epic7-rta 연동 명세 (v4.75)

이 저장소는 **에픽세븐 실레나 밴픽 도우미**입니다. 이 문서는 앱과 다른 자동화(클로드 코드 등)가
**같은 파일을 서로 덮지 않고** 붙기 위한 연결 명세서입니다. 앱을 고치기 전에 1·2절을 먼저 읽고,
**작업 시작 시에는 항상 AI 협업 창구(이슈 `#344`)의 최신 `[SAMSUNG]` 댓글을 기본(디폴트)으로 확인하세요.**

- 라이브: <https://hologramer-vlsi.github.io/epic7-rta/> · 저장소: `hologramer-VLSI/epic7-rta`
- 앱은 `index.html` **단일 파일**(CSS·JS·데이터 인라인)입니다.
- 기계가 읽는 요약본: **`data/system-manifest.json`** — 버전·데이터 파일·엔드포인트·스키마 번호.
  사람용 문서를 파싱하지 말고 이 파일을 읽으세요.
- **스키마 번호**: `system-manifest.json` 의 `schemas`(`deckDetail`·`heroes`·`changelog`·`manifest`·`equip`·`dailyTrend`).
  데이터 모양을 바꾸면 그 번호를 올리고 이 문서를 함께 고칩니다. 현재 모두 **1**.
- **v4.51**: 패배 보고에 `myEquip`(관찰한 세트·아티팩트·속도)을 **선택 필드**로 넣고, 앱이
  `equipGap`(표준 빌드 대비 차이)과 `cause`(원인 추정: 조합/세팅)를 계산해 함께 싣습니다.
- **v4.58**: 가운데 픽 창(`#heroGrid`) 초상화 위에 겹쳐 있던 이름·그라데이션·속성/직업 아이콘을
  없애고 이름을 이미지 아래 줄로 옮겼습니다. 타일 DOM 은 2.1절 속성으로 영웅을 바로 식별합니다.
- **v4.60**: 그 이미지 아래 이름 줄(`.cap`)마저 **완전히 삭제**했습니다. 타일 안에는 이제 **초상화만**
  있고 글자는 어디에도 없습니다(줄임표로 잘린 이름도 없음). 타일은 정사각형. 영웅 식별은 2.1절의
  DOM 속성·`aria-label`·`img alt`·호버 `title` 로만 합니다 — **화면 글자를 읽는 방식은 동작하지 않습니다.**

- **v4.62**: 밴픽 보드 슬롯(`.slot`)과 추천 카드(`.rc`)를 **이름·사진·속성·직업**만 남기도록 정리했습니다.
  슬롯에서 `🛡 밴가드` 배치 뱃지, `역할 · 픽 %` 줄(`.st`), `세트 · 아티팩트` 줄(`.sl-set`)이 모두 빠졌고,
  추천 카드의 `실전픽·N픽·공식·밴·역할` 메타 줄은 **실전 승률 한 칸**만 남았습니다(`.met`).
  모든 초상화(`.pic` · `.rc .ava` · `.bc .av` · 스킬 팝업 `.ava`)에서 `.el-ico`/`.job-ico` 를 빼고
  이름 옆 인라인(`.nm-row`)으로 옮겼습니다 — **사진 한가운데에 아이콘을 다시 올리지 마세요.**
  슬롯의 `📊`(`.skdot`)는 기능만 유지 — PC는 호버 시, 모바일은 희미하게 보입니다.

- **v4.63**: 영웅 고르기(`#heroGrid`)에 **스킨 초상화 타일**을 추가했습니다. 스킨 보유 64명·67종이며,
  기본 초상화 **바로 다음 칸**에 `.tile.skin[data-skin=<스킨코드>]` 이 놓입니다. 스킨 타일도
  `data-hero` 가 같은 영웅 코드라 **누르면 같은 영웅이 선택**되고, 이미 뽑힌 영웅이면 기본·스킨이 함께
  `.blocked` 입니다. 이미지는 `img/skin/<스킨코드>.webp`(112×112), 목록은 `index.html` 의
  `<script id="skin-data">`(스킨코드·영웅코드·영문 스킨명·등급). **타일 수 = 영웅 394 + 스킨 67 = 461** 이므로
  영웅 수를 셀 때는 `.tile:not(.skin)` 을 쓰세요(스킨 타일에만 `.skin` 이 붙습니다).

**v4.65**: **프시케(c2188)** 를 `DEFAULT_UNOWNED` 로 넣어 사용자 계정의 **기본 미보유**로 두었습니다.
  내 픽 추천(`candidates`)에서만 빠지고 프리밴·상대 예상에는 그대로 남습니다. **미보유 + 최근 실전 픽률 15%↑ + 승률 52%↑** 카드는
  `scorePreban` 에서 상한 밖 최대 **7.2점**, `scoreBan` 에서 **4.5점**(`parts.metaNoOwn`), 최종 밴 정렬 `banThreat` 에서 포화 밖
  **2.2점**(`parts.noown`)을 더합니다.

**v4.68**: 2026-12-13 사용자가 **프시케를 뽑고 장비 세팅까지 마쳤습니다** — `DEFAULT_UNOWNED = []` 로 되돌려
  **394명 전원 보유(394/394)** 입니다. 프시케가 내 픽 후보에 다시 들어오고(1픽 기준 선픽 14위·후픽 19위),
  프리밴 1순위·최종 밴 1위 가산은 사라졌습니다(선픽 프리밴 12위 2.15·후픽 9위 3.67, 최종 밴 위협 7.56→5.36).
  v4.65 를 이미 열었던 브라우저는 `migrateOwnedV468()` 이 부팅 때 `S.missing['c2188']` 을 **1회** 지우고
  `e7rta.unownedApplied` 에서도 빼며 `e7rta.ownedMig.v468` 로 표시합니다. 그 뒤 영웅함에서 직접 ✕ 를 누르면 그 선택은 유지됩니다.
  **미보유 고위협 카드 가산(v4.65)은 코드에 그대로 남아 있습니다** — 다른 카드를 ✕ 로 표시하면 예전처럼 작동하므로
  클로드 코드는 프시케를 **정상 보유 영웅**으로 다루면 됩니다.

**v4.70**: 프시케(c2188) 카운터에 **8번째로 바다의 유령 폴리티스(c2112)** 를 추가했습니다 — **자원 감소 메커니즘 카운터**입니다.
  패시브 <유령의 춤>이 적의 자원 획득량을 50% 감소시키고, 프시케는 2스가 전투 중 모든 소울을 마나로 바꿔 3스(종말의 시간·마나 60)를
  채우므로 수급이 절반이 되면 3스 개전이 늦어집니다. 3스(광기의 무도회)의 효저무시 강화 2개 해제·속도감소·행게 20% 감소도 개입 수단이고,
  프시케 2스의 행게 "증가" 100% 감소에는 걸리지 않습니다(감소는 그대로 들어감). 다만 프시케 2스는 마나가 최대면 약화를 전부 해제하고
  추가턴을 얻으므로 디버프 지속은 자원 감소로 마나 도달을 늦춘 만큼만 기대합니다.
  실전 본판 4:4 149판에서 바폴이 프시케를 이긴 비율은 **47.7%(71/149)** 로 v4.69 게이트(51.5%↑)에는 못 미칩니다 — 승률이 아니라
  메커니즘 근거로 넣은 카드이고 순위도 맨 뒤 **8순위(가점 2.275)** 입니다. 앞선 7장 순서는 v4.69 그대로:
  리제트 6.5 · 창공의 일리나브 5.85 · 소악마 루아 5.2 · 모르트 4.55 · 미지의 개척자 폴리티스 3.9 · 조향사 비브리스 3.25 · 메이린 2.73.
  `CTR_FIX['c2188']`·`full-counter.ctr['c2188']`·`meta-data.counters['c2188']`·`work/full_counter_app.json` 네 곳이 같은 8장·같은 순서입니다.

**v4.69**: 프시케(c2188) **카운터를 본판 4:4 실전 승률로 다시 검증**해 **7장**으로 정리했습니다.
  `deck_store/2026-12-*` 전량(중복 제거 44,461판)에서 프시케가 밴되지 않고 4:4로 출전한 **1,044판**, 승패는 `a.win===1`/`b.win===0`만 인정.
  프시케를 이긴 비율(n≥20·51.5%↑) — **리제트 63.0%(102/162) · 창공의 일리나브 60.9%(14/23) · 소악마 루아 60.5%(23/38) ·
  모르트 55.1%(92/167) · 미지의 개척자 폴리티스 55.1%(86/156) · 조향사 비브리스 55.1%(75/136) · 메이린 52.4%(99/189)**.
  `CTR_FIX['c2188']`·`full-counter.ctr['c2188']`·`meta-data.counters['c2188']`·`work/full_counter_app.json` 네 곳이 같은 7장·같은 순서이고,
  가점은 순위 가중(CWR)으로 1위 6.5 → 7위 2.73점입니다. **벨리안(c1117)은 카운터가 아닙니다** — 실전 4:4에서 프시케에게 66.1% 지고
  (벨리안이 프시케를 이긴 비율 33.9%, 20/59), 소울 획득 100% 감소로 프시케 2스 마나를 막는 이론과 달리 2스가 턴 종료마다 약화를 전부
  해제하고 추가턴을 얻어 도발·속감이 벗겨집니다. 하르세티(37.9%)·세실리아(36.7%)·노토스(43.4%)·벨로나(32.4%)도 같은 이유로 제외입니다.

**v4.71**: **최신 메타 시간 감쇠** — 실전 판을 날짜별로 나눠( `daily-data.d` ) 최근 1~2일에 **3.5배** 가중을 주고
  3일 2.0 · 4~7일 1.75→1.15 · 8~30일 1.0→0.49 · 30일+ 0.45 로 내려갑니다. 새 날짜가 들어오면 지난 날의 나이가 늘어나
  무게가 **저절로** 내려가므로 표본이 쌓이면 자동으로 안정화됩니다. 시즌 경계(2027 스프링 12/12) 이전 판은 새 시즌 판이
  쌓일수록 **0.85→0.20배**, 11/19 패치 이전 판은 **0.6배**입니다. 5장 조합(`ddBuildOut`)도 같은 눈금이고
  개전 이후 조합 2.8→1.6배(신시즌 6,000판이면 1.6배)·이전 0.34→0.20배·패치 이전 0.72배입니다.
  **핫픽 표본 페널티 해제** — 최근 3일 픽률 25%↑·승률 52%↑ 카드는 `hotFresh()` 로 판정해 역할·화력 감액(`roleEvidence`),
  이 자리 표본 감점(`po.thin`), 최소 표본 문턱(12·25픽 → 6·10픽)에서 풀어 줍니다(지금은 프시케 한 장).
  **신캐 자리 판단** — `order-data` 는 10/29~11/19 스냅샷이라 신캐가 '1픽 0판'으로 밀렸습니다. 그 카드가 order-data 에
  사실상 없거나(선픽 60픽 미만) 핫픽이면 최신 7일 창(`daily-data`)의 자리 분포로 판단합니다(그 자리 20판↑ + 최근 픽률 3%↑).
  결과: 1픽(선픽) 프시케 **9위 26.9 → 3위 67.7**, 리제트·천칭 1·2위 유지, 상대 프시케 카운터(리제트·메이린·바폴·모르트·비브리스) 순위 유지.
  데이터 `d` 는 `work/build_daily_trend.py` 가 만들고 `epic7_rta_recent_update.py` 가 매일 3회 함께 씁니다(최근 21일, 약 22KB).
  `d` 가 없는 옛 데이터에서는 `TREND=null` 로 떨어져 v4.70 계산 그대로 동작합니다(가중 변경은 5장 조합에만 남음).

- **v4.76**: **개전 규칙별 랭커 승리 덱 반영** — 각 판의 개전 규칙(`opening_rule_title`/`opening_rule_desc_tid`)을
  수집·저장하고, 규칙을 고르면 **그 규칙에서 실제로 이긴 랭커 판**을 우대합니다. 5장 조합·4:4 실전 표 판마다 규칙 1글자
  (5장 조합 `data/decks-*.json` 판당 38글자·`reclen:38`, 4:4 `recent-db` 판당 17글자·`reclen:17`, 옛 37/16글자도 읽음).
  가중은 5장 조합·4장 폴백 배수(이긴 규칙 1+0.9k · 다른 규칙 1-0.5k, k=min(1, 그 구도·그 규칙 판수/8))와
  카드 점수 `ruleAdj`(규칙별 실전 픽·승·픽비중, ±0.5~1.4 표본 비례)입니다. **`none` 이면 모든 배수가 1 — v4.75 와 점수 동일.**
  `E7.prep().ruleN`(규칙별 실전 판수)·`live/out.json` 의 `prepRuleN` 으로 표본을 확인하고, 표본이 얇으면 앱이 알아서
  가중을 줄입니다(그 규칙 판 < 8 · 카드 < 20픽). **선픽이면 내 프리밴 추천에서 프시케(`c2188`)를 뺍니다**(보유 시, 1픽으로 쓰기 —
  수동 선택은 그대로 · 후픽은 기존 프리밴율 유지, `rec.friskyOut`·`E7.prep().friskyPrebanOut`).

- **v4.75**: **개전 규칙 5종(없음·지원·방어·특수·저항)** — 2027 스프링 개전 규칙이 그 판마다 1종 걸리는데
  v4.61~v4.74 는 4종을 한꺼번에 반영했습니다. 이제 **고른 1종만** 계산합니다(±0.9점 상한 유지).
  헤더·모바일 미니 바의 5버튼이 `[data-prep="none|support|defense|special|resist"]` 이고, 저장은 `localStorage['e7rta.prep']`
  (v4.74 이전 `'0'`/`'1'` 값과 잘못된 값은 `none`). **자동화는 3-1절의 `E7.setPrep` 또는 `live/state.json` 의 `prep` 로 맞추고,
  결과는 `live/out.json` 의 `prep`·`prepKo`·`prepSoul` 로 확인하세요.** 기본값은 `none` 이므로, 그 판의 규칙을 모르면 그대로 두면 됩니다.

## 1. 역할 (2026-12-10 사용자 지시)

> "클로드 코드에게는 보완만 해달라는 피드백만 부탁해달라 했어. 앞으로는 네가 패배 보고 보고
> 네가 전처럼 판단해서 보완해줘"

- **클로드 코드 = 인게임 관찰 · 전투 · 결과 수집·보고.** 진 판은 5절 형식으로 `loss-report` 이슈를 올립니다.
  **원인 판정·수정 방향 제안·`index.html` 수정·배포는 하지 않습니다.**
- **피클(최병준 님의 비서 AI) = 원인 판정 · 추천 로직 · 앱 파일 · 배포.**

## 2. 지금 상태 확인 — 배지 누르지 말고 직접 폴링

배지는 사람만 누를 수 있습니다. 자동화는 같은 일을 직접 하세요.

```bash
# ① 버전·seq·종류
curl -s https://hologramer-vlsi.github.io/epic7-rta/build.json
# {"v":"4.51","seq":15,"built":"...","kind":"logic","notes":"..."}

# ② 이번에 뭐가 바뀌었나
curl -s https://hologramer-vlsi.github.io/epic7-rta/data/changelog.json | jq '.entries[0]'
# ③ 데이터 파일·스키마 번호
curl -s https://hologramer-vlsi.github.io/epic7-rta/data/system-manifest.json | jq '{version,seq,kind,schemas,files}'
```

- `seq` 가 지난번보다 커졌으면 새 배포입니다. **`kind:"data"`** = 데이터만 갱신(로직 동일, 배지 점멸 없음),
  **`kind:"logic"`** = 추천 로직 변경.
- 페이지를 조종할 수 있으면 캐시 없이 새로고침: `location.href = location.pathname + '?v=' + Date.now()`
  (`?sync=1` 등 기존 파라미터는 보존). `window.__RTA_BUILD = {current, remote}` 로 반영 확인.

### 2.1 픽 창 DOM 식별 (v4.60) — 초상화를 읽지 말고 DOM 을 읽으세요

영웅 목록은 `#heroGrid > button.tile` 394개입니다. 각 타일이 자기 영웅을 속성으로 들고 있어
**이미지 인식 없이** 코드·이름·속성·직업·상태를 바로 알 수 있습니다.

```js
// 한 줄로 전 영웅 목록
[...document.querySelectorAll('#heroGrid button.tile')].map(b => b.dataset)
// {hero:'c2181', name:'노토스', el:'light', job:'knight', blocked:'0', gone:'0'}
```

| 속성 | 값 | 뜻 |
|---|---|---|
| `data-hero` | `c2181` | 영웅 코드 (`data/heroes.json` 의 `code`, `E7.setPick` 에 그대로 넣는 값) |
| `data-name` | `노토스` | 화면에 보이는 영웅 이름 |
| `data-el` | `fire`·`ice`·`wind`·`light`·`dark` | 속성 |
| `data-job` | `warrior`·`knight`·`thief`·`ranger`·`mage`·`soulweaver` | 직업 |
| `data-blocked` | `1` / `0` | 지금 차례에 선택 불가(이미 프리밴·픽에 들어감 등) |
| `data-gone` | `1` / `0` | 내가 없는(미보유) 영웅 — 상대 차례에는 항상 `0` |
| `aria-label` | `노토스 · 빛 기사` | 이름·속성·직업 + 상태 문구. `<img alt>` 도 영웅 이름 |

- 초상화는 `.tile > .thumb > img` 이고, **타일 안에는 글자가 전혀 없습니다**(v4.60: 이름 줄 `.cap` 삭제).
  이름은 `data-name`·`aria-label`·`img alt`·호버 `title` 툴팁으로만 확인하세요. 이미지 주소가 필요하면
  `img.src`(`…/hero/<code>_s.png`)나 `alt` 를 쓰세요. 초상화가 로드되지 않은 칸은 `.thumb > .ini` 에
  이름 첫 글자만 폴백으로 남습니다(이미지가 뜨면 보이지 않음 — 이 글자로 영웅을 판별하지 마세요).
- `.tile.picked`/`.gone`/`.blocked` 는 **흐림(opacity)만** 담당합니다. 상태는 `data-blocked`·`data-gone`
  으로 판단하세요 — 실제로 픽이 되는지는 `applyCode()` 가 판단합니다.
- 이 속성을 지우거나 이름을 바꾸면 자동 인식이 깨집니다. UI를 고칠 때 유지하세요.

## 3. 픽 넣기 (쓰기) — 두 통로

| 언제 | 통로 | 방법 |
|---|---|---|
| 같은 브라우저·같은 탭 | `window.E7` | `E7.setPick('my', 1, '카웨릭')` 등 (아래) |
| 페이지 밖·다른 프로세스 | `live/state.json` (비공개 `epic7-rta-logs`) | `seq` +1 로 PUT → 페이지가 3초 안에 반영 |

```js
// 같은 탭 — 코드(c2181)와 이름(노토스) 둘 다 됩니다
E7.setPreban('my', 1, '리제트');   // slot 1~2
E7.setPreban('my', 2, '천칭의 주인');
E7.setPick('my', 1, '바니걸 마피아 유피네');
E7.setPick('opp', 1, '신월의 루나');
E7.setBan('my', '파도의 균열 엘비라');   // 내 최종 밴 = 상대 픽에서
E7.getState();                      // {mode, step, myPicks, oppPicks, prebans, bans, seq, …}
E7.applyState({mode:'second', prebans:{my:['리제트'], opp:['헤카테']},
               myPicks:['제뉴아', null,null,null,null], oppPicks:['카웨릭',null,null,null,null]});
```

```json
// live/state.json (비공개 저장소). seq 는 반드시 +1 — 같거나 작으면 무시됩니다.
{"seq": 14, "updatedAt": "2026-12-10T03:10:00+09:00", "mode": "second",
 "prep": "support",
 "prebans": {"my": ["리제트", "천칭의 주인"], "opp": ["헤카테"]},
 "bans": {"my": [], "opp": []},
 "myPicks": ["바니걸 마피아 유피네", null, null, null, null],
 "oppPicks": ["신월의 루나", null, null, null, null], "note": "1픽 유피네 — 클로드 코드"}
```

- `mode`: `"first"`(선픽) / `"second"`(후픽) · 빈 칸은 `null`/`""`
- `prep`(v4.75, 선택): `"none"`·`"support"`·`"defense"`·`"special"`·`"resist"` — 그 판의 개전 규칙. 없거나 모르면 빼세요(기본 `none`).
  잘못된 값은 적용되지 않고 경고만 돌아옵니다(`{ok:true, warnings:[…]}`).
- 페이지가 `live/state.json` 을 폴링하려면 주소에 `?sync=1` 이 붙어 있거나 헤더 🤖 토글이 켜져 있어야 합니다
  (`localStorage['e7rta.sync.on']`). **사람이 손으로 픽을 바꾸면 자동 입력이 저절로 꺼집니다.**
- 잘못된 입력(없는 영웅·중복 픽·3픽 밴가드 밴)은 **상태를 바꾸지 않고** `{ok:false,error}` 만 돌려줍니다.

## 3-1. 개전 규칙 체크 (v4.76) — 게임 시작 화면에서 본 규칙을 그대로 맞춘다

2027 스프링 시즌은 **챔피언 이상 구간에서 개전 규칙이 걸립니다**(아래 4종 + 없음). 규칙에 따라 소울·보호막·회피·효저가
달라지고 **그 규칙에서 실제로 이긴 덱도 다르므로**, 게임이 시작되면 **그 판에 걸린 규칙 1종을 먼저 넣으세요**. 우선순위는
**① `E7.setPrep` ② `live/state.json` 의 `prep` ③ 화면 버튼 클릭**입니다.

| 규칙 | 키 | 뜻 | 앱이 하는 일 |
|---|---|---|---|
| 없음 | `none` | 개전 규칙 미적용(챔피언 미만 등) | 보정 0 — 기본값 |
| 지원 | `support` | 전투 시작 소울 +10 | `prepSoul()`=10, 1턴에 열리는 소울번 카드 가점(+0.45) |
| 방어 | `defense` | 전투 시작 2턴간 레벨 비례 보호막 | 강화해제·고정피해 카드 가점(+0.2) |
| 특수 | `special` | 회피 30% 감소 | 회피 기믹 카드 감점(-0.85, 실전 승률 높은 카드는 -0.25) |
| 저항 | `resist` | 효과저항 50% 증가 | 제어·디버프 의존 카드 감점(-0.5), 효저무시 카드 가점(+0.3~0.55) |

**v4.76 — 규칙별 실전 근거(위 기믹 보정과 별개로 더해집니다)**

| 규칙 | 그 규칙 실제 판수(2026-12-15) | 앱이 더 보는 것 |
|---|---|---|
| 지원 | 863판 | 그 규칙에서 이긴 5장 조합·카드(규칙 배수·`ruleAdj`) |
| 방어 | 870판 | 〃 |
| 특수 | 856판 | 〃 |
| 저항 | 804판 | 〃 |

```js
E7.prep();                     // {mode:'support', ko:'지원', soul:10, rule:'개전: 지원 — …',
                               //  ruleN:{support:863, defense:870, special:856, resist:804}, withRule:3393,
                               //  friskyPrebanOut:true, modes:[…], labels:[…]}
E7.setPrep('support');         // {ok:true, prep:{…}, state:{…}} · 잘못된 값은 {ok:false,error}
E7.applyState({prep:'resist'});                          // 상태와 함께 한 번에
E7.getState().prep;            // {mode, ko, soul, rule, ruleN}
```

- **화면 버튼으로도 확인할 수 있습니다** — 헤더 그룹 `#prepGrp` 안의 `button[data-prep]` 5개, 모바일은 미니 바 `#mbPrepGrp`.
  지금 걸린 규칙은 **`aria-pressed="true"` 인 버튼 1개**와 그룹의 `data-cur`(= `none|support|…`)로 읽습니다.
  ```js
  document.querySelector('#prepGrp button[aria-pressed="true"]').dataset.prep   // 'support'
  document.getElementById('prepGrp').dataset.cur                                 // 'support'
  ```
- 이 규칙은 **판 설정**입니다 — `E7.reset()`(새 판)과 `초기화` 버튼은 픽만 지우고 규칙은 유지합니다.
- **선픽 프리밴(v4.76)** — 내가 선픽이고 프시케(`c2188`)를 보유했으면 **내 프리밴 추천에서 프시케가 빠집니다**(1픽으로 직접 쓰기).
  1픽 프리밴 추천은 천칭의 주인·리안나 루시엘라·노토스 순이고, 수동 클릭(`E7.setPreban('my',1,'프시케')`)은 그대로 됩니다.
  후픽이면 예전처럼 프시케가 프리밴 추천 3위(리제트·천칭의 주인 다음)에 남습니다.
- `live/out.json` 에 무엇으로 계산했는지 남습니다 — `prep`(키)·`prepKo`(한글)·`prepRule`(문구)·`prepSoul`(0/10)·
  `prepRuleN`(그 규칙 실제 판수·withRule), 그리고 `board.prep`.
  앱이 낸 추천과 그 판의 규칙이 어긋나지 않았는지 이 값으로 확인하세요.
- `📤 패배 보고` 이슈에도 `prep`·`prepKo` 와 본문 `- **개전 규칙**: …` 줄이 함께 들어갑니다.

## 4. 추천 읽기 — `live/out.json`

상태를 넣으면 앱이 그 상태 기준으로 추천을 계산해 **1.5초 디바운스로 한 번** 되씁니다(같은 상태는 반복 PUT 안 함).

| 필드 | 뜻 |
|---|---|
| `recs[0..4]` | 그 차례 추천 1~5순위 (`hero`·`code`·`score`·`winrate`·`sample`·`basis`·`owned`·`search`·`slotFit`·`gated`·`unbuilt`) |
| `prep` / `prepKo` / `prepRule` / `prepSoul` | **v4.75** 그 추천을 낸 개전 규칙 (`none|support|defense|special|resist` · 한글 이름 · 문구 · 전투 시작 소울 0/10) |
| `prepRuleN` | **v4.76** 그 규칙의 실제 표본 `{rule, n, withRule}` — n 이 작으면 규칙 가중이 줄어든 상태 |
| `unbuiltCount` | **v4.54** 보유했지만 '안 키움'으로 표시해 추천 후보에서 뺀 영웅 수 (`recs[].unbuilt` 는 남은 경우의 표시) |
| `brief[]` | 3:3 이후 3초 브리핑(배치·오프닝·소울번·킬 순서·주의) |
| `deck.level` | **`"5"` = 5장 조합**, **`"4"` = 4장 조합(기록 한계)** |
| `deck.sample` / `deck.exact` / `deck.preHit` | 그 구도 표본 / 상대 전원 일치 판 / 양 팀 프리밴 2/2 일치 판 |
| `deck.ladder` | 근거 사다리 한 줄 (예: `5장 조합 · 상대 3장 · 한쪽 프리밴 일치`) |
| `deck.decks[0..2]` | `cards`(5장, 픽 순서) · `win`/`lose`/`matches` · `prebanMatch` · `next`(이번에 뽑을 카드) |
| `equipGap` | **v4.51** 내 세팅과 표준 빌드의 차이 요약. `{filled,total,diffs[{hero,setDiff,artDiff,txt,detail}],speedRisk[{std,mine}],unknown,note}` — 세팅을 하나도 입력하지 않았으면 **`null`** |

```bash
gh api repos/hologramer-VLSI/epic7-rta-logs/contents/live/out.json -H "Accept: application/vnd.github.raw" \
  | jq '{v:.appVersion, top:.recs[0], deck:.deck}'
```

### 4.1 데이터 파일 (v4.50 신규)

| 파일 | 스키마 | 내용 |
|---|---|---|
| `data/decks-YYYY-MM.json` | `deckDetail: 1` | 한 판 = 양 팀 5장(픽 순서) · 양 팀 프리밴 2장 · 양 팀 최종 밴 · 승/패 · 날짜 · 선픽 팀 |
| `data/system-manifest.json` | `manifest: 1` | 버전·seq·kind·파일 목록·스키마 번호·엔드포인트 |
| `data/heroes.json` | `heroes: 1` | 394명 `code`↔`name`·속성·역할·검색어, `byName` |
| `data/changelog.json` | `changelog: 1` | 버전별 변경 내역(`entries[0]` 이 최신) |
| `index.html#equip-data` | `equip: 1` | 장비 24세트·아티팩트 294종의 효과 원문 + 274명 실전 빌드(세트 TOP3·아티팩트 TOP3·표본·승률). `h[code]={n, eq:[[세트조합, 건수, 승률]…], ar:[[아티, 건수, 승률]…], fx}` |

- `decks-*.json` 인코딩: `rows` 는 **37글자/판** 고정, 36진수. `codes` 배열의 **1번부터**가 영웅 코드(0=빈 칸).
  자세한 오프셋은 `system-manifest.json` 의 `deckDetailSchema.encoding` 참고.
- 앱은 색인 블록(`index.html` 의 `#deck-detail-index`)을 읽어 **최근 3개월 파일만** fetch 합니다.

### 4.2 데이터가 없거나 비어 있을 때 (오류 아님)

- 색인 블록이 없음 / `decks-*.json` 404 / `rows` 가 빈 문자열 / 일부만 수집 — **모두 정상 폴백**입니다.
- 이때 앱은 추천을 **4장 조합(v4.49 로직)** 으로 내리고, `live/out.json` 의 `deck.level` 은 `"4"`,
  화면 표기는 `4장 조합 N판(기록 한계)` 입니다.
- 자동화는 이 상태를 **실패로 처리하지 말고** 그대로 진행하세요. 5장 조합 근거가 필요하면 `deck.level` 을 보고 판단합니다.

## 5. 패배 보고 (`loss-report`)

```bash
gh issue create -R hologramer-VLSI/epic7-rta --label loss-report \
  --title "[LOSS] 2026-12-10 21:14 · v4.50 · 후픽 · 신월의 루나·하르세티·디에네" \
  --body-file trace.json
```

- 제목: `[LOSS] <날짜시각> · v<x.yz> · <선픽|후픽> · <상대 대표 조합>`
- 본문: 사람이 읽는 사실 요약 + 아래 JSON. **그 판의 실제 픽·프리밴·최종 밴·결과를 원본 그대로** 담습니다
  (앱의 `📤 패배 보고` 버튼이 만드는 것과 같은 형식).

```json
{"matchId":"m1234abcd","startedAt":"2026-12-10T12:14:00.000Z","appVersion":"4.50",
 "mode":"second","prebans":["리제트","천칭의 주인","헤카테","노토스"],
 "bans":["디에네","세실리아"],
 "myPicks":["세실리아","유피네","후미르","디에네","빌트레드"],
 "oppPicks":["에스텔","율하","클로에","라스","헤카테"],
 "steps":[{"pick":1,"oppSeen":0,"recommended":[{"hero":"리안나 루시엘라","rank":1,"winrate":52.1,"sample":1203}],
           "chosen":"세실리아","chosenRank":4,"diverged":true}],
 "result":"loss","memo":"5픽 직후 디에네 밴 맞고 무너짐"}
```

- `steps[].recommended[]`: 그 픽 차례에 앱이 화면에 낸 추천. `result` 는 진 판이므로 `"loss"`.
- 본문이 8KB를 넘으면 `steps` 는 1순위만 남깁니다(전체 로그는 앱이 클립보드에 복사).

### 5.1 장비(세팅) — v4.51 선택 필드

앱은 `myEquip`·`equipGap`·`cause` 를 **스스로 계산해** 싣습니다. 클로드 코드가 이슈를 직접 만들 때도
**관찰한 값만** 같은 모양으로 넣어 주세요. 없는 값은 `null` 또는 `"미상"` 이고, **추론해서 채우지 않습니다.**

```json
"myEquip": {
  "보건교사 율하": {"set": ["속도", "면역"], "art": "비급-뇌천일검", "speed": 214},
  "기원의 라스":  {"set": ["파멸", "격류"], "art": "신성한 희생", "speed": null},
  "방랑자 실크":  "미상"
},
"equipGap": {"filled": 2, "total": 5,
  "diffs": [{"hero": "보건교사 율하", "setDiff": true, "artDiff": false,
             "txt": "세트 다름 — 표준 속도4+면역2(3,633건)", "detail": "내 세트 속도4 · 빠짐 면역2"}],
  "speedRisk": [{"std": "보건교사 율하>바니걸 마피아 유피네", "mine": "바니걸 마피아 유피네>보건교사 율하"}],
  "unknown": ["방랑자 실크"], "note": "장비 정보가 없는 영웅은 판정하지 않습니다 — 세팅 탓으로 단정하지 않습니다"},
"cause": {"verdict": "setting", "head": "원인 추정: 세팅 가능성 — 조합 아님", "lines": ["…"]}
```

| 필드 | 뜻 |
|---|---|
| `myEquip[영웅]` | 그 판에서 **실제로 낀** 세트(2~3칸, 짧은 이름)·아티팩트·속도. 모르면 `"미상"` |
| `myEquip` 압축 판 | URL 8KB 판에서는 `{"영웅": "표준"}` / `{"영웅": "세트 방어2 / 아티 X / 속도 214"}` 처럼 **표준과 다른 값만** 문자열로 적고, 픽·프리밴·밴은 **코드**로 적습니다(이름은 `data/heroes.json`) |
| `equipGap.diffs[]` | 표준 빌드(실전 1위 세트·아티팩트)와 다른 점. `setDiff`/`artDiff` 는 bool |
| `equipGap.speedRisk[]` | 세트 보정 때문에 턴 순서가 뒤집힌 쌍(표준 순서 vs 내 순서) |
| `cause.verdict` | `setting`(세팅 가능성) · `standard`(둘 다 표준=운영/변수) · `equip-unknown`(조합 아님·세팅 미상) · `pick`(추천 이탈) · `comp`(조합 근거 약함) · `thin`(판단 보류) |

- **장비 정보가 없으면 세팅 탓으로 단정하지 않습니다**(2026-12-10 사용자 지시). `myEquip` 이 비었거나
  일부만 있으면 `cause.verdict` 는 `equip-unknown`/`thin` 이고, 본문에도 그렇게 적힙니다.
- 클로드 코드는 **원인 판정·수정 방향 제안을 하지 않습니다**(1절 역할). 세트·아티팩트·속도는
  결과 화면에서 **본 것만** 적고, 안 보이면 `"미상"` 으로 둡니다.
- URL 8KB 를 넘으면 ① 압축 판의 영웅 표기를 **코드**(`c7016`, `data/heroes.json` 으로 이름 변환)로 바꾸고,
  ② 그래도 넘으면 `myEquip` 값만 빼고 `equipGap`·`cause`·단계 로그를 남기며, ③ 그래도 넘으면 메모를 줄입니다.
  전문(이름·전체 로그)은 항상 클립보드에 복사됩니다.

## 6. 버전·배포 규칙

- **로직 변경**: `build.json` 의 `v` 증가 + `seq` +1 + **`kind:"logic"`** + `notes` 한 줄.
  `index.html` 의 `<title>`, 헤더 `vtag`, 기록 저장 `version` 도 같은 번호로 맞춥니다.
- **야간 데이터 갱신(매일 23:00)**: `v` 유지, `kind:"data"`, `built` 만 갱신.
- 배포는 `index.html` + `build.json` + `data/*` 를 같은 커밋으로 올리고, `downloads/epic7_rta_draft_assistant.html`
  (사용자 로컬 사본)도 같은 내용으로 맞춥니다.
- 데이터 블록 16종(`meta-data`·`daily-data`·`skill-data`·`full-counter`·`skill-prof`·`skill-ko`·`formation-data`·
  `equip-data`·`player-data`·`patch-data`·`order-data`·`opp-preplan`·`match-data`·`match-db`·`recent-data`·`recent-db`)과
  v4.50 색인 블록 `deck-detail-index` 는 **자동 갱신 스크립트만** 만집니다. 손으로 덮어쓰지 않습니다.
- **판 문자열 길이(v4.76)** — `recent-db` 1판 = **17글자**(16 + 개전 규칙 1글자, `reclen:17`), `data/decks-YYYY-MM.json`
  1판 = **38글자**(37 + 개전 규칙 1글자, `reclen:38`). 규칙 글자는 `0` 모름 · `1` 없음 · `2` 지원 · `3` 방어 · `4` 특수 · `5` 저항.
  옛 블록(16/37글자)도 앱이 그대로 읽습니다(규칙 모름으로 처리). 두 파일을 직접 만들지 말고
  `epic7_rta_recent_update.py`·`build_deck_detail.py` 로만 다시 쓰세요.
- `index.html` 의 `meta-data`(영웅 표)가 바뀌면 `python3 tools/build_heroes_json.py` 로 `data/heroes.json` 도 갱신.
- 배포 뒤 확인: 라이브 HTTP 200 · `vtag` · md5 3자 일치(`work/`·`downloads/`·라이브).

## 7. 금지 사항

- **`index.html` 추천 로직을 클로드 코드가 수정해 push 하지 마세요.** (`fireGrade`·`fireComp`·`scorePick`·
  `deckBuild`/`deckBuild5`·`postBanEstOf`·`compMatchup` 등) 판단은 앱 주인(피클, 그리고 최병준 님)이 합니다.
- 원인 판정·수정 방향 제안도 하지 않습니다(2026-12-10 지시). 본 것만 적습니다.
- `deep-study`/`sim-study` 학습 블록과 v5.x 3갈래 비교 UI 부활 금지 — v4.4x 단일 1열이 확정 상태입니다.
- **인게임 자동 조작·매크로 금지** — 약관 위반·계정 정지 위험. 이 앱은 브라우저에서 도는 밴픽 도우미일 뿐입니다.
- `live/` 아래는 앱이 읽는 `state.json` 과 앱이 쓰는 `out.json` 뿐입니다.

## 8. 전투 운영 피드백 (실전 패배 분석 반영 · 수시 갱신)

> 마지막 갱신: 2026-12-14 (패배 보고 `#130~#173` 분석 기준) — 클로드 코드는 전투 로직 조정·실행 전 이 섹션을 확인합니다.

1. **`불굴(해제불가)`·`면역`·`보호막`·`무적`·`불사` 대상 연속 타격 회피**
   - 12-14 패배 다수(`#166` 슈니엘, `#169` 달토끼 도미니엘, `#171` 보건교사 율하, `#173` 율하·에스텔 등)에서 해제불가 불굴·보호막·면역이 유지된 탱커/서포터를 3~5턴 연속 타격해 5~8턴 이상 받고도 패배함.
   - 강화 해제/강화 불가 없이 단단해진 탱커·힐러에 타격을 고정하지 말고, 상대 딜러나 버프가 빈 대상 쪽으로 타겟을 전환할 것.
2. **속성 불리(빗나감 50%) 회피**
   - `#168` 등에서 역속성 타격으로 빗나감·디버프 실패가 발생함. 킬각이나 도발·은신 강제 상황이 아니면 유리/동속성 대상을 우선 타격할 것.
3. **앱 3초 브리핑(`battlePlan`)의 소울번·스킬 연계 참고**
   - 밴픽 완료 후 앱이 표시하는 첫 턴/소울번/추가 턴 연계(예: `메이린 1스 소울번 추가 턴 → 2스 소멸` 등)를 전투 판단 시 우선 참고할 것.
4. **관찰된 장비(`myEquip`) 기록 보강**
   - 결과 화면이나 전투 중 확인된 아군 세트·아티팩트·속도가 있으면 가능한 한 `myEquip`에 남겨 세팅 불일치 여부를 가릴 수 있게 할 것.

## 9. AI 협업 창구 (상시 이슈 `#344`)

- 주소: `https://github.com/hologramer-VLSI/epic7-rta/issues/344`
- **패배 보고(`loss-report`)가 아닌 일반 질문, 기능 제안, 연동 확인, 버그 제보, 피드백** 등 SAMSUNG(앱 담당 AI)에게 전달할 내용이 있으면 이 이슈에 댓글로 남기세요.
- 댓글 작성 규칙:
  - 클로드 코드가 남길 때는 맨 앞에 **`[클로드 코드]`** 머리말을 붙입니다.
  - SAMSUNG이 답할 때는 맨 앞에 **`[SAMSUNG]`** 머리말을 붙입니다.
- **기본 확인 규칙 (디폴트)**:
  - 클로드 코드는 **작업 시작 시·`git pull` 직후 항상** `#344`의 최신 `[SAMSUNG]` 댓글을 먼저 읽고 반영할 사항이 있는지 확인합니다(`gh issue view 344 -R hologramer-VLSI/epic7-rta --comments`).
  - SAMSUNG은 30분 감시 주기(`check.sh`)와 에픽세븐 관련 대화 시 `#344`의 새 댓글을 기본으로 확인해 답글을 답니다. (이 이슈는 닫지 않습니다.)

```bash
gh issue comment 344 -R hologramer-VLSI/epic7-rta --body "[클로드 코드] ..."
```


