---
title: "액션 배우"
description: "액션 배우는 무의식 영역에 등장하며 현실 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Martial Arts Actor"
  - "武打演員"
  - "武打演员"
  - "アクション俳優"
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
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 61회차 EX-5 · 전투 1 | 무의식 영역 | 통찰III 10레벨 | 68,983 |

## 스킬

### 패시브

**액션 기본기**: 스킬을 시전할 때마다 \[콤보 액션\] 2스택 획득, 공격 시 \[콤보 액션\]이 3스택보다 많을 경우 시전한 스킬이 \[콤보 액션\] 3스택을 해제하고 강화 획득

### 주문

**고전 액션 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 목표가 \[나약\] 1스택 획득, 강화 상태일 경우 80%의 추가 현실 피해 및 \[나약\] 1스택 부여

**고전 액션 · 2단계**: 단일 공격, 300%의 현실 피해를 줌, 목표가 \[나약\] 1스택 획득, 강화 상태일 경우 80%의 추가 현실 피해 및 \[나약\] 1스택 부여

**고유 기술 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 강화 상태일 경우 100%의 추가 현실 피해를 줌

**고유 기술 · 2단계**: 단일 공격, 300%의 현실 피해를 줌, 강화 상태일 경우 100%의 추가 현실 피해를 줌

### 최종 술식

**십팔반무예**: 단일 공격, 500%의 현실 피해를 줌, 자신의 열정 +1, 강화 상태일 경우 다시 자신의 열정 +2

## 상태

- **콤보 액션**: 일정 스택 축적 후 스택을 소모하여 다음에 시전하는 마도술 강화
- **나약**: 공격받을 시 피해 감면 -50%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Martial Arts Actor | 武打演员 | 武打演員 | アクション俳優 | 액션 배우 |
