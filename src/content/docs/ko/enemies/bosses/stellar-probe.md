---
title: "천체 탐사기"
description: "천체 탐사기는 메아리의 섬에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Stellar Probe"
  - "星體勘測器"
  - "星体勘测器"
  - "星体観測機"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerConfig.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerEpisodeMo.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 천체의 흉조 3 | 메아리의 섬 | 통찰III 1레벨 | 104,321 |

## 스킬

### 패시브

**우주의 속도**: 턴 종료 시 자신이 \[보호막\] 또는 \[카운터\]를 보유하고 있으면 \[우주의 속도\] 획득, 1턴간 지속.

### 주문

**붙잡힌 사람 · 1단계**: 단일 공격, 160%의 현실 피해를 줌.

목표의 HP가 50%보다 높을 경우,

60%의 추가 현실 피해를 줌.

**붙잡힌 사람 · 2단계**: 단일 공격, 240%의 현실 피해를 줌.

목표의 HP가 50%보다 높을 경우,

90%의 추가 현실 피해를 줌.

**악의 없는 사람 · 1단계**: 자신 카운터, \[도발\] 상태 진입,

받는 피해 40% 감소. 1턴간 지속.

**악의 없는 사람 · 2단계**: 자신 카운터, \[도발\] 상태 진입,

받는 피해 40% 감소. 2턴간 지속.

### 최종 술식

**스타 퓨처 워즈·프롤로그**: 광역 공격, 모든 적군에게 200%의 현실 피해를 줌. 명중 시 대상에게 1턴간 \[무장 해제\] \[침묵\] 상태 부여.

## 상태

- **보호막**: 지속시간 동안 피해 1회 방어.
- **카운터**: 지속적인 카운터 상태 부여, 공격받을 시 효과 발동.
- **우주의 속도**: 받는 피해 30% 감소. 받는 고정 피해 60% 증가.
- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **무장 해제**: 공격 유형 일반 주문 사용 불가.
- **침묵**: 버프, 디버프, 치료, 카운터 유형 일반 주문 사용 불가.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Stellar Probe | 星体勘测器 | 星體勘測器 | 星体観測機 | 천체 탐사기 |
