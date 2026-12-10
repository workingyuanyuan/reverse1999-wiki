---
title: "경계의 식사"
description: "경계의 식사는 메아리의 섬에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Wary Munchalo"
  - "警戒的慢慢吞"
  - "警戒するノロリン"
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
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 산귀 SP-2 | 메아리의 섬 | 통찰III 50레벨 | 391,432 |

## 소개

> 씹고, 씹고, 또 씹는 크리터.
>
> 그것은 엄청난 식욕과 독특하게 소화해 낸 찌꺼기로 크리터 회사에서 종신 계약을 따냈다.

## 스킬

### 패시브

**대식가**: 모든 \[속성 감소\]에 면역. 행동 후마다 \[확대\] 2스택 획득, 턴 종료 시 모든 적군의 HP를 최대 HP×0.5%만큼 천천히 삼킴

**통증을 식욕으로**: 전투 진입 및 2턴 종료 시마다 \[경계\] 상태 진입. 공격받을 시 \[경계\] 상태일 경우 \[확대\] 1스택 획득

### 주문

**건치 · 1단계**: 자신 치료, 공격×200%의 HP 회복

**보온층 · 1단계**: 자기 강화, \[견고\] 3스택 획득

### 최종 술식

**‘식’도 때도 없이**: 자신 치료, 잃은 HP 20% 회복, \[확대\] 10스택 획득

## 상태

- **확대**: 최대 HP 1% 증가(중첩 가능)
- **경계**: 받는 피해 30% 감소, 공격받은 후 열정 +1
- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Wary Munchalo | 警戒的慢慢吞 | 警戒的慢慢吞 | 警戒するノロリン | 경계의 식사 |
