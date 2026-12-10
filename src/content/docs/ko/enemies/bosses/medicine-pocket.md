---
title: "메디슨 포켓 (보스)"
description: "메디슨 포켓 (보스)는 무의식 영역에 등장하며 정신 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Medicine Pocket (Boss)"
  - "兔毛手袋（首領）"
  - "兔毛手袋（首领）"
  - "メディスンポケット（ボス）"
  - "Medicine Pocket"
  - "兔毛手袋"
  - "メディスンポケット"
  - "메디슨 포켓"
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
| 영감 | 암석 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 54회차 EX-5 · 전투 1 | 무의식 영역 | 통찰III 10레벨 | 58,441 |

## 소개

> 기본 스킨

## 스킬

### 패시브

**숲의 방울**: 최종 술식 시전 후 모든 아군이 메디슨 포켓 공격×80%의 HP 회복.

**약물 최대치**: 처치당할 시 공격자의 열정, 신기한 빛이 0으로 감소

**숲의 방울**: 최종 술식 시전 후 모든 아군이 위험한 의사 공격×80%의 HP 회복.

### 주문

**본래 습관 · 1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**본래 습관 · 2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**본래 습관 · 3단계**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**연금 용기 · 1단계**: 광역 치료, 모든 아군이 사용자

공격×80%의 HP 회복.

\[견고\] 1스택 추가 부여.

**연금 용기 · 2단계**: 광역 치료, 모든 아군이 사용자

공격×120%의 HP 회복.

\[견고\] 1스택 추가 부여.

**연금 용기 · 3단계**: 광역 치료, 모든 아군이 사용자

공격×200%의 HP 회복.

\[견고\] 1스택 추가 부여.

### 최종 술식

**26개의 2차 반응**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 목표에게 1턴간 \[기절\] 부여. 공격 후 자신의 열정 +1

## 상태

- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **기절**: 행동 불가

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Medicine Pocket | 兔毛手袋 | 兔毛手袋 | メディスンポケット | 메디슨 포켓 |
