---
title: "보제토 공략"
description: "보제토의 성능과 운용은 4.2 버전에서 问就是操作解决, 雪霁霁_의 평가를 받았다."
aliases:
  - "Bozzetto guide"
  - "波澤蒂攻略"
  - "ポツェッティ攻略"
  - "波泽蒂攻略"
appliesTo: "4.2 버전, 중국 서버; 问就是操作解决, 雪霁霁_의 공략 2건(Bilibili, 2026-12-10~2026-12-11 게시, 2026-12-22, 2026-12-23 확인)"
lastVerified: 2026-12-23
caveat: "모든 수치와 평가는 제작자가 해당 행의 조건에서, 자신이 플레이한 버전과 서버를 기준으로 낸 것이다."
sources:
  - title: "【重返未来1999】波泽蒂角色测评解析 (Bilibili, 问就是操作解决, 2026-12-11)"
    url: https://www.bilibili.com/video/BV1wfCWzAEDp/
  - title: "【1999新五星】没诺蒂卡值得练吗？强度怎么样？波泽蒂机制讲解+配队解析 (Bilibili, 雪霁霁_, 2026-12-10)"
    url: https://www.bilibili.com/video/BV1sZCjzSEvr/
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

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 팁 | 형상 상승폭까지 고려하면 제작자는 형상 0 노티카의 약 90%로 본다. |
| 팁 | 제작자는 답글에서 조건을 밝힌다. 최대 형상일 때 형상 0 노티카의 약 80~90%로, 꽤 표준적인 5성 딜러다. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 이유 | 5성 신혈 메인 딜러로, 노티카의 하위 대안이며 동급 대체는 되지 못한다. |
| 팁 | 제작자는 그녀를 위해 신혈 파티를 갖추는 것은 권하지 않지만, 이미 파티가 있다면 육성을 권한다. |
| 이유 | 암석 영감이라 포커스 플래시백에서 암석 영감이 상성 우위인 전투의 광역 성능이 매우 좋다. 무료 캐릭터이니 아군이 갖춰졌다면 육성을 권한다. |
| 이유 | 신혈 딜러로서 HP 소모는 아군이 채워 줘야 한다. 6성이 아닌 5성 기준으로 보면 자체 버프와 순환 수단이 많아 훌륭한 설계다. |
| 팁 | 5성으로서 과도기에 쓸 수 있고, 이 파티로 일부 스테이지는 문제없이 깰 수 있다. |

## 의지

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 팁 | 센티널의 귀향의 애도사나 노티카의 마음의 묘비명을 쓴다. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 팁 | 의지는 노티카 전용인 마음의 묘비명을 그대로 쓰면 된다. |

## 공명

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 팁 | 공명 변조는 불시의 의아함을 추천한다. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 팁 | 공명은 HP 위주로, 공명 변조는 불시의 의아함을 쓴다. |

## 파티

### 신혈 파티

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 멤버 | 보제토 + [제멜바이스](/ko/arcanists/semmelweis/) + 애슐링 + [루부스카](/ko/arcanists/rubuska/) |

### 신혈 파티

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 멤버 | 보제토 + [센티널](/ko/arcanists/sentinel/) 또는 [제멜바이스](/ko/arcanists/semmelweis/) + 애슐링 + [루부스카](/ko/arcanists/rubuska/) |
| 비고 | 노티카가 없을 때. 루부스카는 광상. |
| 이유 | 그녀의 메커니즘은 치명타를 많이 주므로 메커니즘상 센티널과 잘 맞는다. 다만 노티카와 제멜바이스가 모두 없는 파티는 전체 HP 소모 수단이 부족해 신혈이 매우 느리게 쌓인다. |
| 팁 | 센티널은 짧은 전투에 맞는다. 최종 술식을 두 번만 돌릴 수 있는 전제에서 두 번 쓰고, 매번 피해를 최대한 높인다. |
| 팁 | 긴 전투에는 제멜바이스를 넣어 전체 HP 소모와 받는 피해 감소를 확보하고, 보제토가 3턴마다 안정적으로 최종 술식을 쓰게 한다. 하나는 상한을, 하나는 안정을 노린다. |
| 팁 | 센티널은 반드시 보제토의 오른쪽에 두어 그녀에게 탄환을 걸게 한다. |
| 팁 | 3턴마다 최종 술식을 쓰는 방식으로 짧은 전투에서는 꽤 안정적이지만, 적의 공격에 다소 좌우된다. 긴 전투에서는 제멜바이스를 넣는 편이 더 안정적이다. |

| 캐릭터 | 의지(雪霁霁_) |
| --- | --- |
| 보제토 | 마음의 묘비명 |

## 카드 운용

|  | [问就是操作解决](https://www.bilibili.com/video/BV1wfCWzAEDp/) |
| --- | --- |
| 팁 | 카드 운용은 간단하다. 최대 3층까지 쌓이는 버프 카드를 되도록 많이 쓴다. |
| 팁 | 루부스카가 광상이라면 그녀의 공격 카드도 쓸 수 있다. |
| 팁 | 제멜바이스의 최종 술식이 아직 준비되지 않았다면 손패 새로고침을 고려하고, HP를 깎는 카드를 노린다. |
| 팁 | 루부스카의 최종 술식은 광상으로 지속 시간이 늘었으므로 바로 써도 된다. |

|  | [雪霁霁_](https://www.bilibili.com/video/BV1sZCjzSEvr/) |
| --- | --- |
| 팁 | 센티널을 넣으면 카드 운용이 빡빡해진다. 기존 신혈 파티는 버프를 켜면 치면 되지만, 이 파티는 손패로 아군 전체 HP를 깎아야 한다. 제멜바이스라면 최종 술식으로 전체 HP를 깎으니 크게 신경 쓰지 않아도 된다. |
| 팁 | 이 파티는 전체 HP 소모 수단이 부족해 루부스카의 첫 번째 주문의 비중이 매우 높다. 자기 HP만 깎는 것보다 전체 HP를 깎는 편이 훨씬 낫다. |
| 팁 | 애슐링은 초반 몇 턴 동안 버프 카드를 최대한 써서 상한까지 쌓는다. |
| 팁 | 그녀 자신의 버프 카드는 최대 3층, 3턴 지속되며 새로 얻을 때마다 지속 시간이 갱신된다. 상승폭이 크고 추가 공격도 주므로, 있으면 거의 매 턴 쓴다. |
| 팁 | 남은 카드는 HP를 깎는 카드를 우선한다. 탄환을 건 뒤에는 루부스카의 공격 카드 비중이 매우 높으며, 이 파티에서는 전체 HP 소모가 가장 중요하다. |
