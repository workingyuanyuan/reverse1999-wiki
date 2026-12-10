---
title: "포겟미낫"
description: "포겟미낫은 2ND에 등장하며 정신 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "포겟미낫의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Forget Me Not"
  - "勿忘我"
  - "ミュオソティス"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 암석 |
| 피해 유형 | 정신 |
| 등장 챕터 | [2ND 밤은 부드러워라](/ko/enemies/2nd/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 2ND-13 | 스토리 모드 | 통찰I 1레벨 | 9,022 | 1 |
| 2ND-13 | 하드 모드 | 통찰I 22레벨 | 15,257 | 2 |

## 소개

> 모든 것을 재건하고자 하는 이름 없는 자.
>
> 독사의 혈청 2방울, 침묵 1스푼, 굴욕 3g,
>
> 손가락 두 개 정도 크기의 후회하지
>
> 않는 마음, 영원히 잊지 못하는 어제 5온스.

## 스킬 세트 1

2ND-13 · 스토리 모드

### 패시브

**포겟미낫**: 공격받은 후 HP가 50%보다 낮을 시 잃은 HP의 50% 회복, \[복수 인형\] 상태 진입(최대 1회 발동)

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**심연의 악장 · 1단계**: 단일 공격, 100%의 정신 피해를 줌.

자신이 보유한 \[속성 증가\]

\[버프 상태\]가 2개 이상인 경우,

대상에게 1턴간 \[석화\] 상태 부여.

**심연의 악장 · 2단계**: 단일 공격, 150%의 정신 피해를 줌.

자신이 보유한 \[속성 증가\]

\[버프 상태\]가 2개 이상인 경우,

대상에게 1턴간 \[석화\] 상태 부여,

\[나약\] 1스택 부여.

**공허의 악장 · 1단계**: 광역 공격, 적군 2명에게 135%의

정신 피해를 줌. 자신이 보유한

\[속성 증가\] \[버프 상태\] 1개당

15%의 추가 정신 피해를 줌.

**공허의 악장 · 2단계**: 광역 공격, 적군 2명에게 200%의

정신 피해를 줌. 자신이 보유한

\[속성 증가\] \[버프 상태\] 1개당

25%의 추가 정신 피해를 줌.

### 최종 술식

**지옥에서 본 천국**: 광역 공격, 모든 적군에게 240%의 정신 고정 피해를 줌. 명중 시 대상에게 3턴간 \[부식\] 상태 부여. 턴 종료 시마다 현재 HP 35%의 고정 피해를 받음, 받는 피해는 사용자 최대 HP의 35%를 초과하지 않음.

## 스킬 세트 2

2ND-13 · 하드 모드

### 패시브

**완고**: HP를 10% 잃을 때마다

받는 피해 5% 감소.

**포겟미낫**: 공격받은 후 HP가 50%보다 낮을 시 잃은 HP의 50% 회복, \[복수 인형\] 상태 진입(최대 2회 발동)

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**심연의 악장 · 1단계**: 단일 공격, 100%의 정신 피해를 줌.

자신이 보유한 \[속성 증가\]

\[버프 상태\]가 2개 이상인 경우,

대상에게 1턴간 \[석화\] 상태 부여.

**심연의 악장 · 2단계**: 단일 공격, 150%의 정신 피해를 줌.

자신이 보유한 \[속성 증가\]

\[버프 상태\]가 2개 이상인 경우,

대상에게 1턴간 \[석화\] 상태 부여,

\[나약\] 1스택 부여.

**공허의 악장 · 1단계**: 광역 공격, 적군 2명에게 135%의

정신 피해를 줌. 자신이 보유한

\[속성 증가\] \[버프 상태\] 1개당

15%의 추가 정신 피해를 줌.

**공허의 악장 · 2단계**: 광역 공격, 적군 2명에게 200%의

정신 피해를 줌. 자신이 보유한

\[속성 증가\] \[버프 상태\] 1개당

25%의 추가 정신 피해를 줌.

### 최종 술식

**지옥에서 본 천국**: 광역 공격, 모든 적군에게 240%의 정신 고정 피해를 줌. 명중 시 대상에게 3턴간 \[부식\] 상태 부여. 턴 종료 시마다 현재 HP 35%의 고정 피해를 받음, 받는 피해는 사용자 최대 HP의 35%를 초과하지 않음.

## 상태

- **복수 인형**: 피해 보너스 +30%, 흡혈률 +30%, 행동 후 현재 HP의 15%를 잃음(해제 불가)
- **석화**: 행동 불가, 현실 피해 공격을 받은 후 해제.
- **나약**: 공격받을 시 피해 감면 -50%(적용 후 1스택 감소)
- **부식**: 턴 종료 시 현재 HP에 따른 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Forget Me Not | 勿忘我 | 勿忘我 | ミュオソティス | 포겟미낫 |
