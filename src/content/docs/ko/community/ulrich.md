---
title: "울리히 공략"
description: "울리히의 성능과 운용은 4.1 버전에서 暴雨科算日记의 평가를 받았다."
aliases:
  - "Ulrich guide"
  - "烏爾里希攻略"
  - "ウルリッヒ攻略"
  - "乌尔里希攻略"
appliesTo: "4.1 버전, 중국 서버; 暴雨科算日记의 공략 1건(Bilibili, 2026-11-13 게시, 2026-12-25 확인)"
lastVerified: 2026-12-25
caveat: "모든 수치와 평가는 제작자가 해당 행의 조건에서, 자신이 플레이한 버전과 서버를 기준으로 낸 것이다."
sources:
  - title: "【出牌手法】4.1版本 露西/组长电能队 最新养成与出牌手法 配队/共鸣/心相/调频/站位 (Bilibili, 暴雨科算日记, 2026-11-13)"
    url: https://www.bilibili.com/video/BV16tWi6AEB3/
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: key_binding.json(기본 키)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: fight_technique.json(전투 기술 튜토리얼)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightViewHandCard.lua(패, 키, 턴 시작)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global, 글로벌 클라이언트 112.0.1112: FightOperationDataMgr.lua(행동 종료 조건, 적 고정)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
---

## 기본 조작키

| 동작 | 마우스 또는 터치 | 키보드(PC) |
| --- | --- | --- |
| 주문 또는 최종 술식 시전 | 카드를 클릭 | 1~9, 패의 왼쪽 끝부터 센다 |
| 카드 이동, 두 장 융합 | 카드를 드래그 | 없음 |
| 적을 목표로 고정 | 적을 클릭 | Q: 왼쪽. E: 오른쪽 |
| 이번 턴의 모든 행동 취소 | 행동 구역을 클릭 | R |

- 같은 주문이고 단계도 같은 두 장이 나란히 놓이면 한 단계 높은 한 장으로 융합된다.
- 카드 시전과 이동은 각각 행동을 1회 쓰며, 마지막 행동을 쓰면 턴이 저절로 시작된다([조작법](/ko/systems/controls/)).

## 주문과 통찰

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 이유 | 광상 레벨 4인 그가 전력 50을 지니고 음송 카드 두 장을 손에 남긴 채, 구조 분석과 빈도 분석이 모두 있을 때 최종 술식을 쓰면 행동 1회로 전력 55를 주입한다. 먼저 30, 턴 종료 시 15, 음송 중에 자동으로 쓰는 두 장으로 10이다. |

## 파티

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 팁 | 이니그마가 없으면 제작자는 그의 전력 파티를 대체로 권하지 않는다. |

### 메인 딜러로 쓰는 전력 파티

|  | 暴雨科算日记 |
| --- | --- |
| 멤버 | [이니그마](/ko/arcanists/enigma/) + [카론](/ko/arcanists/charon/) + [울리히](/ko/arcanists/ulrich/) + [리아논](/ko/arcanists/rhiannon/) |
| 비고 | 1~4번 자리는 이니그마, 카론, 광상 울리히, 리아논. |
| 팁 | 메인 딜러일 때는 3턴에 최종 술식을 쓰고 두 턴 안에 열정 5를 다시 모은 뒤, 이후에는 Lv.1 전기장에서만 쓴다. |
| 팁 | 이 파티는 카드 운용에 여유가 매우 많아, 제작자는 끝없는 튜닝을 자주 써서 그의 주문을 만들라고 권한다. |

| 캐릭터 | 의지(暴雨科算日记) | 비고 |
| --- | --- | --- |
| 이니그마 | 세 번째 신뢰 또는 해답의 경계 | 생존 압박이 클 때는 4번 자리에서 해답의 경계. |
| 카론 | 씨앗을 향한 속삭임 | — |
| 울리히 | 초침의 서식지 | — |
| 리아논 | 어제의 가벼운 빗소리 | — |

## 카드 운용

|  | [暴雨科算日记](https://www.bilibili.com/video/BV16tWi6AEB3/) |
| --- | --- |
| 이유 | 형상 0 이니그마와 함께라면 상한 50 때문에 카드에 쓸 전력이 10만 남아 음송 카드를 세 장 남겨도 주입량은 늘지 않는다. 형상 1 이니그마면 달라진다. |
| 팁 | 리아논이 있는 루시 파티에서는 1턴에 음송 카드 두 장을 쓰고 3턴에 갱신한다. 이후 최종 술식은 Lv.1 전기장에서만 쓰고, 그 사이에 음송 카드를 한 장 끼운다. |
