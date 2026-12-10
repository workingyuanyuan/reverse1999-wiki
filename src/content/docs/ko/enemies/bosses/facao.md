---
title: "법조"
description: "법조는 메아리의 섬에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Facao"
  - "法曹"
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
  - title: "Reverse: 1999 Wiki (Fandom), Facao (Enemy), 판 19016"
    url: https://reverse1999.fandom.com/wiki/Facao_(Enemy)?oldid=19016
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 산귀 5 | 메아리의 섬 | 통찰III 10레벨 | 202,297 |

## 소개

> 패성의 형법을 관리하는 자.
>
> 백성의 마음 속에는 저울이 하나씩 있고, 그에게는 정의를 펼치는 검 한 자루 뿐이다.

## 스킬

### 패시브

**은덕과 위엄의 겸비**: 공격 및 공격받은 후 \[늠름\] 1스택 획득. 공격 후 \[늠름\]을 4스택 이상 보유한 경우 모든 \[늠름\]을 소모하여 1회 공격 추가.

**철 가면**: 최대 HP 10%를 잃을 때마다 피해 감면 5% 증가

해당 턴에 직접 행동하지 않은 경우, 턴 종료 시 자신의 최대 HP 25%를 회복하고 자신이 \[격앙\] 2스택 획득, 최대 4회 발동

### 주문

**징계의 길 · 1단계**: 단일 공격, 180%의 현실 피해를 줌. 명중 시 목표가 \[방비\] 상태에 빠짐. 공격 전 목표가 이미 \[방비\] 상태일 경우 40%의 현실 피해를 추가로 주고, 이후 \[방비\] 제거.

**징계의 길 · 2단계**: 단일 공격, 210%의 현실 피해를 줌. 명중 시 목표가 \[방비\] 상태에 빠짐. 공격 전 목표가 이미 \[방비\] 상태일 경우 60%의 현실 피해를 추가로 주고, 이후 \[방비\] 제거.

**관용은 없다 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 목표의 현실 방어 20% 감소, 2턴간 지속.

**관용은 없다 · 2단계**: 광역 공격, 적군 2명에게 140%의 현실 피해를 줌. 명중 시 목표의 현실 방어 20% 감소, 2턴간 지속.

### 최종 술식

**백성과 도의 사이**: 광역 공격, 모든 적군에게 320%의 현실 피해를 줌. 자신에게 \[격앙\] 1스택 부여.

## 상태

- **늠름**: 버프 각인, 일부 주문 효과 강화.
- **격앙**: 공격 시 피해 보너스 +50%(적용 후 1스택 감소)
- **방비**: 디버프 각인, 특정 공격을 받을 시 추가 효과 발동.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Facao | 法曹 | 法曹 | 法曹 | 법조 |
