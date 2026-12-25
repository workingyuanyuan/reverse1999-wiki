---
title: "루부스카 공략"
description: "루부스카의 성능과 운용은 4.2 버전에서 春风满马, 雪霁霁_, 麒麟Kt의 평가를 받았다."
aliases:
  - "Rubuska guide"
  - "野樹莓攻略"
  - "ルブシカ攻略"
  - "野树莓攻略"
appliesTo: "4.2 버전, 중국 서버; 春风满马, 雪霁霁_, 麒麟Kt의 공략 3건(Bilibili, YouTube, 2026-12-10~2026-12-11 게시, 2026-12-21, 2026-12-22, 2026-12-25 확인)"
lastVerified: 2026-12-25
caveat: "모든 수치와 평가는 제작자가 해당 행의 조건에서, 자신이 플레이한 버전과 서버를 기준으로 낸 것이다."
sources:
  - title: "【重返未來1999】這是狂想？明明是重做！野樹莓&伽菈波那「狂想」增幅解析！角色簡評 增幅效果 開啓建議 心相共鳴 (YouTube, 春风满马, 2026-12-13)"
    url: https://www.youtube.com/watch?v=afrg5-vvA-U
  - title: "【重返未来1999】这是狂想？明明是重做！野树莓&伽菈波那「狂想」增幅解析！角色简评 增幅效果 开启建议 心相共鸣 (Bilibili, 春风满马, 2026-12-11)"
    url: https://www.bilibili.com/video/BV1EuC4zPEkp/
  - title: "【1999】狂想改命成功！野树莓最新测评（雪霁献唱版） (Bilibili, 雪霁霁_, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1GHCLzxEPx/
  - title: "【1999角色解析】爱丝琳+狂想野树莓薪血队测评 I 配队/出牌轴/共鸣心相/技能详解/实战解析 (Bilibili, 麒麟Kt, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1CwC6zLEQD/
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

## 역할과 평가

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 이유 | 광상으로 버프 수치와 최종 술식 유지율이 오르고, 부족했던 기능도 더해진다. 제어 해제와 면역, 아군 전체의 열정 저장, 신혈 아군의 최종 술식이 보유 카드 최대치를 차지하지 않는 것이다. |
| 팁 | 신혈 파티를 쓴다면 그녀의 광상 해방을 강력히 추천한다. |
| 이유 | 광상 후 단일 대상 지원은 피해 보너스 60%, HP 약 5,100, 마법 위력과 최종 술식 위력 약 27%, 치명타 피해 약 27%다. |
| 팁 | 4.2 버전 기준으로 광상 후의 그녀는 신혈 파티의 최고 생존 캐릭터이며 파티 밖에서도 믿을 만하다. 보호, 열정 회전, 스탯 지원이 신혈 아군에 거의 기대지 않고, 열정 저장도 페르히타처럼 조건이 없다. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 이유 | 광상의 상승폭은 매우 크지만, 실은 새로 나온 신혈 힐러라면 갖춰야 할 강도가 되었을 뿐이다. 이전의 그녀는 메커니즘도 수치도 부족해 너무 약했기 때문이다. |
| 팁 | 제작자의 추산으로는 광상 후 그녀가 신혈 파티에 더해 주는 피해 상승은 합계 약 40~50%로, 이전보다 상당히 크다. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 이유 | 필드에 있는 동안 파티 전체에 턴마다 제어 면역 4회와 열정 3 저장을 주고, 신혈 최종 술식도 손패 한도에 들지 않는다. 부족한 것은 페르히타의 30% 피해 감소뿐인데, 맞아도 신혈이 쌓이므로 제작자는 합당하다고 본다. |

## 주문과 통찰

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 이유 | 광상 후 발상 3으로, 그녀가 필드에 있기만 하면 아군이 매 턴 4회까지 제어에 면역된다. 다른 조건은 없다. |
| 이유 | 광상 후에는 두 번째 주문에도 제어 해제가 붙어, 해제가 필요한 환경에서도 신혈 파티가 외부에서 파투투를 데려올 필요가 없어졌다. |
| 이유 | 자신에게만 넘친 열정을 3점 저장하던 패시브가, 광상 후에는 아군 모두에게 3점씩 저장한다. |
| 이유 | 발상 3으로 아군 신혈 캐릭터 전원의 최종 술식이 보유 카드 최대치에 포함되지 않아, 최종 술식으로 손패가 막히던 문제가 사라진다. |
| 이유 | 광상 후 첫 번째 주문이 자신만이 아니라 아군 전체의 HP를 깎게 되어, 애매하던 카드가 한 장으로 신혈 4점을 만드는 평범한 카드가 됐다. 신혈 파티 안에서도 효율이 상위권이다. |
| 이유 | 광상 후에는 그림자 옷의 최종 술식 위력이 300점당에서 200점당으로 바뀌고 같은 양의 마법 위력도 붙는다. 형상 0에서 최종 술식 위력은 약 15%에서 약 25%로 오르고 같은 양의 마법 위력이 더해진다. |
| 이유 | 광상 후에는 최종 술식으로 그림자 연회를 줄 때 최대 HP 4,000마다 피해 보너스 12%를 더해 최대 60%가 된다. 최대 HP 20,000이면 최대치에 닿고, 신혈 아군이 최대 HP를 올려 주지 않아도 쉽게 달성한다. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 이유 | 가장 중요한 변화는 신혈 아군의 최종 술식이 손패 상한을 차지하지 않게 된 것이다. 예전에는 버프 카드도 노티카의 반격 카드도 쓰지 못해 매우 답답했다. |
| 이유 | 광상 후에는 열정 저장이 아군 전체에 적용되어 범용성이 오르고, 센티널이나 제멜바이스처럼 순환이 빠른 아군도 최종 술식을 마음껏 쓸 수 있다. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 이유 | 최종 술식의 피해 보너스 60%는 파티 전체가 아니라 대상 한 명에게 적용된다. |

## 형상

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 팁 | 광상이 형상 1 효과의 일부를 주지만, 형상 1은 나머지 부분으로 여전히 피해를 올린다. 둘 다 있으면 효과가 3턴 지속된다. |

## 공명

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 팁 | 공명을 올리고 변조를 포식으로 맞추는 것을 적극 권한다. 모든 메커니즘이 최대 HP에 연동되고, 광상은 최대 HP에 따라 피해 보너스를 주며, 공명으로 올릴 수 있는 것은 남이 아닌 자신의 HP뿐이기 때문이다. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 팁 | 신혈 파티에서 공명을 올리는 순서는 노티카 다음인 두 번째다. |
| 팁 | 제작자가 꼽은 공명 변조는 포식이다. |

## 광상

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 이유 | 광상은 약 2,465 HP(기초 HP 1,040과 18%)에 해당해 공명을 10에서 15로 올린 2,289보다 많다. 그녀 자신의 HP는 그림자 옷의 최대치도 높인다. |
| 이유 | 이제 그림자 옷 200마다 치명타 피해, 마법 위력, 최종 술식 위력이 1%씩 오르며, 풀 형상이면 100마다 오른다. |
| 이유 | 최종 술식 버프가 1턴 더 유지되고 최대 60% 피해 보너스가 추가된다. 그녀의 HP가 2만이면 최대치가 된다. |

## 파티

### 신혈 파티

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 멤버 | [노티카](/ko/arcanists/nautika/) + 애슐링 + [루부스카](/ko/arcanists/rubuska/) + [제멜바이스](/ko/arcanists/semmelweis/) 또는 [리아논](/ko/arcanists/rhiannon/) |
| 비고 | 노티카, 애슐링, 루부스카 3인은 고정. 리아논은 형상이 높고 상성 우위일 때만. |

| 캐릭터 | 의지(麒麟Kt) | 비고 |
| --- | --- | --- |
| 루부스카 | 방랑 즉흥곡 | 전용 의지. |

## 카드 운용

|  | [春风满马](https://www.youtube.com/watch?v=afrg5-vvA-U) |
| --- | --- |
| 팁 | 광상 후 최종 술식 버프가 1턴에서 2턴으로 늘고, 형상 1이면 3턴 지속된다. 아낀 행동 횟수는 신혈을 더 모으는 데 쓸 수 있다. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1GHCLzxEPx/) |
| --- | --- |
| 팁 | 광상 후 첫 번째 주문은 노티카처럼 아군 전체의 HP를 깎으며, 그녀의 경우 현재 HP의 10%다. 최종 술식 순환이 부족할 때 쓰면 이득이 가장 크다. |

|  | [麒麟Kt](https://www.bilibili.com/video/BV1CwC6zLEQD/) |
| --- | --- |
| 팁 | 공격 카드가 이제 파티 전체 HP의 10%를 소모해 쓸 만하지만 우선순위는 아니다. 노티카의 세 번째 스킬과 제멜바이스의 최종 술식은 20%를 소모한다. |
