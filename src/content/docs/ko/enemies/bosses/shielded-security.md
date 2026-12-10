---
title: "진압 경찰"
description: "진압 경찰은 각성 영역에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Shielded Security"
  - "防暴員警"
  - "防暴警察"
  - "機動警察"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekWalk_2HeartResultView.lua(각성 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 12회차 EX-3 · 전투 2 | 각성 영역 | 통찰III 20레벨 | 158,062 |

## 소개

> 런던 경찰청 소속의 이들은 생존과 자신 뒤의 가족을 위해 질서를 지킨다.
>
> 규율을 잘 지키고 변화는 원치 않는다. 방패는 그가 악인에게 베풀 수 있는 최대한의 관용이다.

## 스킬

### 패시브

**재생Ⅰ**: 보유한 열정 1포인트당

피해 회복 10% 증가.

**업신여기기**: 턴 시작 시 아군이 2명 이상 생존한 경우, 자신의 열정 +1. 아군 퇴장 시 자신의 열정 -1

### 주문

**엄포 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**엄포 · 2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

**훈계 · 1단계**: 광역 강화, 모든 아군이 주는 피해 15% 증가, 받는 피해 15% 감소, 2턴간 지속

**훈계 · 2단계**: 광역 강화, 모든 아군이 주는 피해 20% 증가, 받는 피해 20% 감소, 2턴간 지속

### 최종 술식

**무력 복종**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 자신은 \[도발\] \[마비 카운터\] 효과 획득, 받는 피해 50% 감소, 1턴간 지속.

## 상태

- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **마비 카운터**: 공격받은 후 상대에게 \[마비\] 1스택 부여.
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Shielded Security | 防暴警察 | 防暴員警 | 機動警察 | 진압 경찰 |
