---
title: "늑대인간"
description: "늑대인간은 무의식 영역에 등장하며 정신 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "The Werewolf"
  - "狼人"
  - "人狼"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 58회차 EX-7 · 전투 2 | 무의식 영역 | 통찰III 45레벨 | 327,940 |

## 소개

> 피에 굶주린 잔인한 몬스터.
>
> 평소에는 선량한 사냥꾼이자 인내심 있는 대장장이, 친근한 이웃이다. 어쨌든 그들은 사람들에게 친절하다. 보름달이 뜨는 밤을 제외하면.

## 스킬

### 패시브

**연속 행동Ⅰ**: 행동 횟수 +1

**우두머리 늑대**: 턴 시작 시 모든 아군이 \[공동체 공생\] 3스택 획득, 다른 아군 퇴장 시 열정 +5, 필드에 다른 아군이 없을 경우 피해 보너스 50% 증가

**늑대 무리**: 전투 진입 시 \[공동체 공생\] 10스택 획득. \[공동체 공생\] 상태일 경우 공격 시 피해 30% 증가

### 주문

**더러운 물건 · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 높을 경우, 50%의 추가

정신 피해를 줌.

**더러운 물건 · 2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 높을 경우, 75%의 추가

정신 피해를 줌.

**불쌍한 사람 · 1단계**: 광역 공격, 적군 2명에게 135%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 낮을 경우, 40%의 추가

정신 피해를 줌.

**불쌍한 사람 · 2단계**: 광역 공격, 적군 2명에게 200%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 낮을 경우, 60%의 추가

정신 피해를 줌.

### 최종 술식

**나보다 시끄러운 녀석들**: 단일 공격, 500%의 정신 피해를 줌. 모든 아군이 사용자 공격×200%의 HP 회복

## 상태

- **공동체 공생**: 공격받을 시 피해를 모든 아군이 분담 및 1스택 제거

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| The Werewolf | 狼人 | 狼人 | 人狼 | 늑대인간 |
