---
title: "미르니 주둔군 보초병"
description: "미르니 주둔군 보초병은 각성 영역에 등장하며 현실 피해를 주는 나무 및 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "미르니 주둔군 보초병의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Mirny Garrison Sentry"
  - "米爾內駐軍哨兵"
  - "米尔内驻军哨兵"
  - "ミールヌイ駐屯地の見張り"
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
| 영감 | 나무, 영혼 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 4회차 EX-4 · 전투 2 | 각성 영역 | 나무 | 통찰III 45레벨 | 235,647 | 1 |
| 13회차 EX-4 · 전투 2 | 각성 영역 | 영혼 | 통찰III 45레벨 | 309,286 | 2 |

## 소개

> 미르니의 책임감 있는 보초병.
>
> 그는 자신이 본 게 절대 곰이 아니라고 확신했다.

## 스킬 세트 1

4회차 EX-4 · 전투 2 · 각성 영역

### 패시브

**군대 제식**: 열정 획득 불가

턴 시작 또는 공격받을 시 \[군령\] 1스택 획득, 최대 6스택 중첩

턴 종료 시 \[군령\] 6스택을 보유한 경우, \[군령\] 6스택을 소모해 최종 술식 1회 시전

**협동 전술**: 최종 술식 시전 시 아군은 \[군령\] 1스택 획득. 퇴장 시 아군의 모든 \[속성 증가\] \[버프 상태\] 해제

### 주문

**사격 보정 · 1단계**: 단일 강화, 공격이 가장 높은 아군은 \[폭발력\] 1스택, \[견고\] 1스택 획득

**사격 보정 · 2단계**: 단일 강화, 공격이 가장 높은 아군은 \[폭발력\] 1스택, \[견고\] 2스택 획득

**철갑탄 · 1단계**: 단일 공격, 180%의 현실 피해를 줌. 명중 시 목표의 현실 방어 -15%, 2턴간 지속

**철갑탄 · 2단계**: 단일 공격, 210%의 현실 피해를 줌. 명중 시 목표의 현실 방어 -15%, 2턴간 지속

### 최종 술식

**협동 추진**: 단일 공격, 300%의 현실 피해를 줌. 공격이 가장 높은 아군은 \[폭발력\] 1스택 획득

## 스킬 세트 2

13회차 EX-4 · 전투 2 · 각성 영역

### 패시브

**군대 제식**: 열정 획득 불가

턴 시작 또는 공격받을 시 \[군령\] 1스택 획득, 최대 6스택 중첩

턴 종료 시 \[군령\] 6스택을 보유한 경우, \[군령\] 6스택을 소모해 최종 술식 1회 시전

**협동 전술**: 최종 술식 시전 시 아군은 \[군령\] 1스택 획득. 퇴장 시 아군의 모든 \[속성 증가\] \[버프 상태\] 해제

### 주문

**사격 보정 · 1단계**: 단일 강화, 공격이 가장 높은 아군은 \[폭발력\] 1스택, \[견고\] 1스택 획득

**사격 보정 · 2단계**: 단일 강화, 공격이 가장 높은 아군은 \[폭발력\] 1스택, \[견고\] 2스택 획득

**철갑탄 · 1단계**: 단일 공격, 180%의 현실 피해를 줌. 명중 시 목표의 현실 방어 -15%, 2턴간 지속

**철갑탄 · 2단계**: 단일 공격, 210%의 현실 피해를 줌. 명중 시 목표의 현실 방어 -15%, 2턴간 지속

### 최종 술식

**협동 추진**: 단일 공격, 300%의 현실 피해를 줌. 공격이 가장 높은 아군은 \[폭발력\] 1스택 획득

## 상태

- **군령**: 격발 허가 획득, 제한 무기 동원 임박
- **폭발력**: 공격 시 피해 보너스 +25%(적용 후 1스택 감소).
- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Mirny Garrison Sentry | 米尔内驻军哨兵 | 米爾內駐軍哨兵 | ミールヌイ駐屯地の見張り | 미르니 주둔군 보초병 |
