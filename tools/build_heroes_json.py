#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""data/heroes.json 생성기 (v4.45)

index.html 의 `meta-data` 블록(392명 영웅 표)에서 코드·이름·속성·역할을 뽑아
`data/heroes.json` 으로 떨어뜨린다. 클로드 코드가 페이지를 열지 않고도
"이 이름의 코드가 무엇인지 / 이 코드가 누구인지"를 바로 알 수 있게 하는 파일이다.

index.html 을 고친 뒤(특히 meta-data 가 갱신된 뒤) 다시 돌린다:

    python3 tools/build_heroes_json.py            # 저장소 루트에서
    python3 tools/build_heroes_json.py path/to/index.html path/to/data/heroes.json

데이터 블록은 읽기만 한다 — meta-data 내용은 건드리지 않는다.
"""
import json
import re
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "index.html"
OUT = Path(sys.argv[2]) if len(sys.argv) > 2 else ROOT / "data" / "heroes.json"

EL = {"fire": "화염", "ice": "냉기", "wind": "자연", "light": "빛", "dark": "어둠", "aether": "에테르"}
JOB = {"warrior": "전사", "knight": "기사", "assassin": "도적",
       "ranger": "사수", "mage": "마법사", "manauser": "정령사"}


def load_block(html: str, block_id: str):
    m = re.search(r'<script id="%s" type="application/json">(.*?)</script>' % re.escape(block_id),
                  html, re.S)
    if not m:
        raise SystemExit("meta-data 블록을 찾지 못했습니다: %s" % block_id)
    return json.loads(m.group(1))


def search_info(name: str):
    """게임 영웅함 검색창 대응 — 이름 원형·공백 제거·마지막 어절(짧은 검색어)·애칭 변형.

    v4.46 : 이슈 #4 "추천 1위가 내 보유/검색에서 안 잡힘" — 자동화가 이름을 그대로 입력했다가
    못 찾는 경우를 줄이기 위해, 어떤 문자열을 넣으면 되는지 데이터로 같이 내보낸다.
    """
    toks = [t for t in str(name).split() if t]
    short = toks[-1] if toks else str(name)
    al = [name, "".join(toks)]
    if len(toks) > 1:
        al.append(short)
    if len(toks) > 2:
        al.append(" ".join(toks[1:]))
    out = []
    for a in al:
        if a and a not in out:
            out.append(a)
    return {"search": name, "searchShort": short, "aliases": out}


def main() -> None:
    html = SRC.read_text(encoding="utf-8")
    meta = load_block(html, "meta-data")
    build = {}
    bj = ROOT / "build.json"
    if bj.exists():
        build = json.loads(bj.read_text(encoding="utf-8"))
    # 앱의 DEFAULT_UNOWNED (기본값 기준 보유 여부) — 실제 보유는 live/out.json 의 recs[].owned 가 최신이다
    # v4.74 : 주석 속 예시(`예) const DEFAULT_UNOWNED = [...]`)를 잡지 않도록 줄 머리에서만 찾는다
    m = re.search(r"^const DEFAULT_UNOWNED = \[([^\]]*)\]", html, re.M)
    default_unowned = [x.strip().strip("'\"") for x in m.group(1).split(",") if x.strip()] if m else []
    # 같은 마지막 어절을 쓰는 영웅(나락의 세실리아 / 바니걸 메이드 세실리아 등) — 짧은 검색어가 모호한 카드 표시
    base_count = {}
    for row in meta.get("heroes", []):
        toks = [t for t in str(row[1]).split() if t]
        if len(toks) > 1:
            base_count[toks[-1]] = base_count.get(toks[-1], 0) + 1

    heroes = []
    by_name = {}
    for row in meta.get("heroes", []):
        code, name, el, job = row[0], row[1], row[2], row[3]
        rarity = row[4] if len(row) > 4 else None
        role = row[5] if len(row) > 5 else ""
        tags = row[6] if len(row) > 6 else ""
        si = search_info(name)
        toks = [t for t in str(name).split() if t]
        amb = len(toks) > 1 and base_count.get(toks[-1], 0) > 1
        h = {
            "code": code,
            "name": name,
            "element": el,
            "elementKo": EL.get(el, el),
            "job": job,
            "jobKo": JOB.get(job, job),
            "rarity": rarity,
            "role": role,
            "tags": [t for t in str(tags).split(",") if t],
            "search": si["search"],
            "searchShort": si["searchShort"],
            "aliases": si["aliases"],
            "searchAmbiguous": amb,
            "owned": code not in default_unowned,
        }
        heroes.append(h)
        by_name[name] = code

    out = {
        "v": build.get("v"),
        "appVersion": build.get("v"),
        "generatedAt": datetime.now(timezone(timedelta(hours=9))).isoformat(timespec="seconds"),
        "source": "index.html#meta-data",
        "count": len(heroes),
        "element": EL,
        "job": JOB,
        "ownedNote": "owned 는 앱 기본값(DEFAULT_UNOWNED) 기준입니다 — 내 실제 보유는 live/out.json 의 recs[].owned · ownedTop 을 보세요.",
        "searchNote": "게임 영웅함 검색창에는 search(이름 원형) 또는 searchShort(마지막 어절)를 넣습니다. searchAmbiguous=true 면 searchShort 가 다른 영웅과 겹치므로 이름 원형으로 검색하세요.",
        "heroes": heroes,
        "byName": by_name,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print("%s — 영웅 %d명 (v%s)" % (OUT, len(heroes), out["v"]))


if __name__ == "__main__":
    main()
