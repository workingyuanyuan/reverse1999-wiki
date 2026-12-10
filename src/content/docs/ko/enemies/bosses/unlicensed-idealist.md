---
title: "무면허 이상가"
description: "무면허 이상가는 무의식 영역에 등장하며 정신 피해를 주는 천체 및 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "무면허 이상가의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Unlicensed Idealist"
  - "無證的理想家"
  - "无证的理想家"
  - "許可を持っていない理想家"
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
| 영감 | 천체, 암석 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 29회차 EX-6 · 전투 1 | 무의식 영역 | 천체 | 통찰III 20레벨 | 88,851 | 1 |
| 30회차 EX-6 · 전투 1 | 무의식 영역 | 천체 | 통찰III 20레벨 | 70,146 | 2 |
| 48회차 EX-4 · 전투 1 | 무의식 영역 | 암석 | 통찰III 1레벨 | 23,491 | 3 |

## 소개

> 낙천적이고 수다스러우며 동정심이 많다. 내성적이라는 단어는 그녀의 성격을 단적으로 드러내는 말일 뿐이다.

## 스킬 세트 1

29회차 EX-6 · 전투 1 · 무의식 영역

### 패시브

**정신분석학으로**: 다른 아군이 공격받을 경우 받는 피해의 50%를 무면허 이상가이(가) 받음

무면허 이상가 공격받을 경우 피해의 10%를 \[공감\]으로 전환하여 저장, \[공감\] 최대치는 무면허 이상가 최대 HP의 2%, \[공감\] 최대치 달성 시 아군을 대신하여 피해를 받을 수 없음

**정신분석학으로Ⅱ**: 전투 진입 시 최대 HP 5% 증가

**정신분석학으로Ⅲ**: \[공감\]이 무면허 이상가 최대 HP의 1% 도달 시, 모든 아군이 자신 최대 HP×2%의 HP 회복

**과거 콤플렉스**: 다른 아군 퇴장 후 자신의 행동 횟수 +1, 피해 보너스 +30%, 피해 감면 +30%, 턴 종료 시 열정 추가로 +1

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**잠재의식 · 1단계**: 단일 공격, 180%의 정신 피해를 줌. 현재 \[공감\]×60%의 추가 고정 피해를 줌

**잠재의식 · 2단계**: 단일 공격, 270%의 정신 피해를 줌. 현재 \[공감\]×80%의 추가 고정 피해를 줌

**연상법 · 1단계**: 단일 강화, 목표가 \[견고\] 2스택 획득

**연상법 · 2단계**: 단일 강화, 목표가 \[견고\] 3스택 획득

### 최종 술식

**원초아, 자아, 초자아**: 단일 공격, 350%의 정신 피해를 줌. 명중 후 현재 \[공감\]×250%의 추가 고정 피해를 줌, 모든 \[공감\] 값 제거

## 스킬 세트 2

30회차 EX-6 · 전투 1 · 무의식 영역

### 패시브

**정신분석학으로**: 다른 아군이 공격받을 경우 받는 피해의 50%를 무면허 이상가이(가) 받음

무면허 이상가 공격받을 경우 피해의 10%를 \[공감\]으로 전환하여 저장, \[공감\] 최대치는 무면허 이상가 최대 HP의 2%, \[공감\] 최대치 달성 시 아군을 대신하여 피해를 받을 수 없음

**정신분석학으로Ⅱ**: 전투 진입 시 최대 HP 5% 증가

**정신분석학으로Ⅲ**: \[공감\]이 무면허 이상가 최대 HP의 1% 도달 시, 모든 아군이 자신 최대 HP×2%의 HP 회복

### 주문

**잠재의식 · 1단계**: 단일 공격, 180%의 정신 피해를 줌. 현재 \[공감\]×60%의 추가 고정 피해를 줌

**잠재의식 · 2단계**: 단일 공격, 270%의 정신 피해를 줌. 현재 \[공감\]×80%의 추가 고정 피해를 줌

**연상법 · 1단계**: 단일 강화, 목표가 \[견고\] 2스택 획득

**연상법 · 2단계**: 단일 강화, 목표가 \[견고\] 3스택 획득

### 최종 술식

**원초아, 자아, 초자아**: 단일 공격, 350%의 정신 피해를 줌. 명중 후 현재 \[공감\]×250%의 추가 고정 피해를 줌, 모든 \[공감\] 값 제거

## 스킬 세트 3

48회차 EX-4 · 전투 1 · 무의식 영역

### 패시브

**정신분석학으로**: 다른 아군이 공격받을 경우 받는 피해의 50%를 무면허 이상가이(가) 받음

무면허 이상가 공격받을 경우 피해의 10%를 \[공감\]으로 전환하여 저장, \[공감\] 최대치는 무면허 이상가 최대 HP의 2%, \[공감\] 최대치 달성 시 아군을 대신하여 피해를 받을 수 없음

**정신분석학으로Ⅱ**: 전투 진입 시 최대 HP 5% 증가

**정신분석학으로Ⅲ**: \[공감\]이 무면허 이상가 최대 HP의 1% 도달 시, 모든 아군이 자신 최대 HP×2%의 HP 회복

**과거 콤플렉스**: 다른 아군 퇴장 후 자신의 행동 횟수 +1, 피해 보너스 +30%, 피해 감면 +30%, 턴 종료 시 열정 추가로 +1

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**잠재의식 · 1단계**: 단일 공격, 180%의 정신 피해를 줌. 현재 \[공감\]×60%의 추가 고정 피해를 줌

**잠재의식 · 2단계**: 단일 공격, 270%의 정신 피해를 줌. 현재 \[공감\]×80%의 추가 고정 피해를 줌

**연상법 · 1단계**: 단일 강화, 목표가 \[견고\] 2스택 획득

**연상법 · 2단계**: 단일 강화, 목표가 \[견고\] 3스택 획득

### 최종 술식

**원초아, 자아, 초자아**: 단일 공격, 350%의 정신 피해를 줌. 명중 후 현재 \[공감\]×250%의 추가 고정 피해를 줌, 모든 \[공감\] 값 제거

## 상태

- **공감**: 카카니아의 주문 효과 강화, 카카니아가 받는 피해 저장
- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Unlicensed Idealist | 无证的理想家 | 無證的理想家 | 許可を持っていない理想家 | 무면허 이상가 |
