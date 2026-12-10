---
title: "‘문’ 너머의 존재"
description: "‘문’ 너머의 존재는 무의식 영역에 등장하며 정신 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "The Thing That Dwells Within the \"Gate\""
  - "“門”中物"
  - "“门”中物"
  - "「扉」の中にあるもの"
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
| 52회차 EX-7 · 전투 1 | 무의식 영역 | 통찰III 45레벨 | 470,468 |
| 52회차 EX-7 · 전투 1 | 무의식 영역 | 통찰III 45레벨 | 470,468 |

## 소개

> 오랜 세월이 흘러 ‘문’ 내벽에서 분리된 ‘갓난아이’.
>
> 피와 살처럼 보이고 숨을 쉰다. 녀석들은 인간의 행동을 어설프게 따라 하고 모든 것을 ‘소화’할 수 있다. 그렇기에 녀석들에게 ‘융합’은 최고의 ‘학습’이다.

## 스킬

### 패시브

**문 속의 환상**: 턴 종료 시 자신 최대 HP 20%만큼 HP 회복. 공격받은 후 자신에게 \[연소\] 3스택 부여(턴마다 최대 2회)

**분신의 고통**: 공격받을 시 \[연소\] 스택당 자신의 치명타 방어 -3%

### 주문

**용해 · 1단계**: 단일 공격, 180%의 정신 피해를 줌. HP 비율이 50%보다 높을 경우 최대 HP를 5% 잃음, 50%의 추가 정신 피해를 줌

**용해 · 2단계**: 단일 공격, 200%의 정신 피해를 줌. HP 비율이 50%보다 높을 경우 최대 HP를 5% 잃음, 80%의 추가 정신 피해를 줌

**파생 · 1단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 목표에게 \[본 이터\] 1스택 부여

**파생 · 2단계**: 광역 공격, 적군 2명에게 225%의 정신 피해를 줌. 목표에게 \[본 이터\] 2스택 부여

### 최종 술식

**피와 살의 산물**: 광역 공격, 모든 적군에게 400%의 정신 피해를 줌. 주 목표가 \[본 이터\] 상태일 경우 이번 공격의 흡혈률 20% 증가

## 상태

- **연소**: 받는 치료 효과 15% 감소(효과 중첩 불가). 턴 종료 시 보유자의 공격×4%에 해당하는 고정 피해를 줌(효과 중첩 가능, 최대 30스택 중첩. 모든 연소는 \[상태 이상\] 1개로 간주. 적용 후 스택 절반 차감).
- **본 이터**: 턴 종료 시 사용자 공격\*5%의 고정 피해를 받음(중첩 가능)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| The Thing That Dwells Within the "Gate" | “门”中物 | “門”中物 | 「扉」の中にあるもの | ‘문’ 너머의 존재 |
