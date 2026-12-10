---
title: "아수라대왕상"
description: "아수라대왕상은 메아리의 섬에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Asura Statue (King)"
  - "阿修羅王像"
  - "阿修罗王像"
  - "アシュラ王像"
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
| 천체의 흉조 6 | 메아리의 섬 | 통찰III 15레벨 | 85,476 |

## 소개

> 거대하고 흉포한 석굴 안의 아수라상,
>
> 손으로는 해와 달을 가리고, 울부짖음은 천둥과 같다.

## 스킬

### 패시브

**철저한 와해Ⅲ**: 전투 진입 시 최대 HP×30%의 \[주법의 가호\] 획득(최대 1회 발동). \[주법의 가호\]를 잃으면 2턴간 \[취약\] 상태 진입.

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**일식 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 대상의 치명타 피해 30% 감소, 1턴간 지속

**일식 · 2단계**: 광역 공격, 적군 2명에게 150%의 현실 피해를 줌. 명중 시 대상의 치명타 피해 30% 감소, 2턴간 지속

**천둥 · 1단계**: 자신 카운터, 1턴간 \[반사\] 상태 진입. 공격받을 시 자신 공격\*100%의 고정 피해 반사

**천둥 · 2단계**: 자신 카운터, 자신의 \[상태 이상\] 정화 및 1턴간 \[반사\] 상태 진입. 공격받을 시 자신 공격×100%의 고정 피해 반사.

### 최종 술식

**천지의 생멸**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. \[보호막\] 상태가 아니면 자신 최대 HP×30%의 \[주법의 가호\] 획득. 3턴간 지속.

## 상태

- **주법의 가호**: 보호막: 치명타 방어 +20%, 피해 보너스 +20%. 취약 상태에 빠지지 않음.
- **취약**: 피해 감면 -30%, 치명타 방어 -30%
- **반사**: 공격받을 시 적에게 고정 피해를 줌.
- **보호막**: 지속시간 동안 피해 1회 방어.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Asura Statue (King) | 阿修罗王像 | 阿修羅王像 | アシュラ王像 | 아수라대왕상 |
