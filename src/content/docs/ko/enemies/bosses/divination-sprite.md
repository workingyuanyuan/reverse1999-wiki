---
title: "점술 요정"
description: "점술 요정은 각성 영역에 등장하며 정신 피해를 주는 나무 및 지능 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "점술 요정의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Divination Sprite"
  - "占卜妖精"
  - "占い妖精"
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
| 영감 | 나무, 지능 |
| 피해 유형 | 정신 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 5회차 EX-4 · 전투 1 | 각성 영역 | 나무 | 통찰III 45레벨 | 455,766 | 1 |
| 10회차 EX-3 · 전투 2 | 각성 영역 | 지능 | 통찰III 20레벨 | 254,707 | 2 |
| 11회차 EX-3 · 전투 1 | 각성 영역 | 나무 | 통찰III 20레벨 | 469,198 | 3 |
| 13회차 EX-3 · 전투 2 | 각성 영역 | 지능 | 통찰III 20레벨 | 254,707 | 2 |
| 15회차 EX-3 · 전투 2 | 각성 영역 | 나무 | 통찰III 20레벨 | 254,707 | 3 |
| 22회차 EX-4 · 전투 1 | 각성 영역 | 지능 | 통찰III 45레벨 | 605,766 | 2 |

## 소개

> 빛과 향기를 쫓는 작은 요정,
>
> 교활하고 민첩하여 막을 수 없다.
>
> 이들은 당신의 향료 상자를 지키기 위해
>
> 모든 것을 희생할 것이다.

## 스킬 세트 1

5회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**장난스러운 마음**: 턴 시작 시마다 \[끝없는 소란\] 획득. 상성 피해를 3회 받은 후 \[끝없는 소란\] 해제.

**상생하기**: 자신의 HP가 다른 아군보다 20% 낮아질 때마다 주는 피해 15% 증가, 받는 피해 15% 감소.

**연속 행동Ⅰ**: 행동 횟수 +1

**조롱의 꿈**: 짝수 턴 시작 시 1턴간 \[도발\] 획득

### 주문

**새총 장난 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**새총 장난 · 2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[실명\] 상태 부여.

**낙석 환송회 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**낙석 환송회 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[공포\] 부여.

### 최종 술식

**오싹한 놀이**: 광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 주 목표가 명중당할 시 2턴간 \[봉인\] 상태 부여

## 스킬 세트 2

10회차 EX-3 · 전투 2 · 각성 영역, 13회차 EX-3 · 전투 2 · 각성 영역, 22회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**장난스러운 마음**: 턴 시작 시마다 \[끝없는 소란\] 획득. 상성 피해를 3회 받은 후 \[끝없는 소란\] 해제.

**상생하기**: 자신의 HP가 다른 아군보다 20% 낮아질 때마다 주는 피해 15% 증가, 받는 피해 15% 감소.

### 주문

**새총 장난 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**새총 장난 · 2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[실명\] 상태 부여.

**낙석 환송회 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**낙석 환송회 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[공포\] 부여.

### 최종 술식

**오싹한 놀이**: 광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 주 목표가 명중당할 시 2턴간 \[봉인\] 상태 부여

## 스킬 세트 3

11회차 EX-3 · 전투 1 · 각성 영역, 15회차 EX-3 · 전투 2 · 각성 영역

### 패시브

**장난스러운 마음**: 턴 시작 시마다 \[끝없는 소란\] 획득. 상성 피해를 3회 받은 후 \[끝없는 소란\] 해제.

**상생하기**: 자신의 HP가 다른 아군보다 20% 낮아질 때마다 주는 피해 15% 증가, 받는 피해 15% 감소.

### 주문

**새총 장난 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**새총 장난 · 2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[실명\] 상태 부여.

**낙석 환송회 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**낙석 환송회 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[공포\] 부여.

### 최종 술식

**오싹한 놀이**: 광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 주 목표가 명중당할 시 2턴간 \[봉인\] 상태 부여

## 상태

- **끝없는 소란**: 치명적인 피해를 받을 시 최대 HP의 30% 회복 및 현재 보유한 모든 열정을 잃음(최대 1회 발동)
- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **실명**: 단일 공격 시 피해 보너스 -30%
- **공포**: 턴 종료 시 열정 -1
- **봉인**: 최종 술식 사용 불가.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Divination Sprite | 占卜妖精 | 占卜妖精 | 占い妖精 | 점술 요정 |
