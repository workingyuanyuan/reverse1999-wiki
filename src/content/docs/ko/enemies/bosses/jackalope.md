---
title: "잭 래빗"
description: "잭 래빗은 1ST 및 각성 영역에 등장하며 정신 피해를 주는 야수 및 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "잭 래빗의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Jackalope"
  - "傑克巨兔"
  - "杰克巨兔"
  - "巨ウサギ・ジャック"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekWalk_2HeartResultView.lua(각성 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 야수, 천체 |
| 피해 유형 | 정신 |
| 등장 챕터 | [1ST 우리들의 시대에](/ko/enemies/1st/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 1ST-04 | 스토리 모드 | 야수 | 1레벨 | 1,197 | 1 |
| 1ST-04 | 하드 모드 | 야수 | 20레벨 | 1,923 | 2 |
| 1회차 EX-1 · 전투 1 | 각성 영역 | 천체 | 통찰II 35레벨 | 49,664 | 3 |
| 8회차 EX-2 · 전투 1 | 각성 영역 | 야수 | 통찰III 1레벨 | 78,248 | 4 |
| 10회차 EX-2 · 전투 2 | 각성 영역 | 천체 | 통찰III 1레벨 | 79,366 | 3 |
| 12회차 EX-1 · 전투 1 | 각성 영역 | 천체 | 통찰II 35레벨 | 54,631 | 3 |

## 소개

> 머리에 거대한 사슴뿔이 있는 토끼형 크리터,
>
> 최초의 목격 기록은 1829년 할로윈 데이이다.
>
> 80년대를 통틀어 가장 재미있었던
>
> 할로윈 데이이며, 다들 그 크리터를 기억하고 있다.

## 스킬 세트 1

1ST-04 · 스토리 모드

### 주문

**생각 용해 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[부식\] 상태 부여, 턴 종료 시마다 현재 HP 15%의 고정피해를 받음, 받는 피해는 사용자 최대 HP의 15%보다 높지 않음

**생각 용해 · 2단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상에게 3턴간 \[부식\] 상태 부여, 턴 종료 시마다 현재 HP 20%의 고정피해를 받음, 받는 피해는 사용자 최대 HP의 20%보다 높지 않음

**마음 엿보기 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**마음 엿보기 · 2단계**: 광역 공격, 적군 2명에게 225%의

정신 피해를 줌.

### 최종 술식

**해피 할로윈**: 광역 공격, 모든 적군에게 260%의

정신 피해를 줌. 자신의 HP가 50%

보다 높을 경우, 130%의 추가 정신

피해를 줌.

## 스킬 세트 2

1ST-04 · 하드 모드

### 패시브

**점핑잭**: 받는 피해가 자신 최대 HP의

30%를 초과하지 않음.

### 주문

**생각 용해 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[부식\] 상태 부여, 턴 종료 시마다 현재 HP 15%의 고정피해를 받음, 받는 피해는 사용자 최대 HP의 15%보다 높지 않음

**생각 용해 · 2단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상에게 3턴간 \[부식\] 상태 부여, 턴 종료 시마다 현재 HP 20%의 고정피해를 받음, 받는 피해는 사용자 최대 HP의 20%보다 높지 않음

**마음 엿보기 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**마음 엿보기 · 2단계**: 광역 공격, 적군 2명에게 225%의

정신 피해를 줌.

### 최종 술식

**해피 할로윈**: 광역 공격, 모든 적군에게 260%의

정신 피해를 줌. 자신의 HP가 50%

보다 높을 경우, 130%의 추가 정신

피해를 줌.

## 스킬 세트 3

1회차 EX-1 · 전투 1 · 각성 영역, 10회차 EX-2 · 전투 2 · 각성 영역, 12회차 EX-1 · 전투 1 · 각성 영역

### 패시브

**점핑잭**: 받는 피해가 자신 최대 HP의

30%를 초과하지 않음.

**완고**: HP를 10% 잃을 때마다

받는 피해 5% 감소.

### 주문

**생각 용해 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[부식\] 상태 부여, 턴 종료 시마다 현재 HP 15%의 고정피해를 받음, 받는 피해는 사용자 최대 HP의 15%보다 높지 않음

**생각 용해 · 2단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상에게 3턴간 \[부식\] 상태 부여, 턴 종료 시마다 현재 HP 20%의 고정피해를 받음, 받는 피해는 사용자 최대 HP의 20%보다 높지 않음

**마음 엿보기 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**마음 엿보기 · 2단계**: 광역 공격, 적군 2명에게 225%의

정신 피해를 줌.

### 최종 술식

**해피 할로윈**: 광역 공격, 모든 적군에게 260%의

정신 피해를 줌. 자신의 HP가 50%

보다 높을 경우, 130%의 추가 정신

피해를 줌.

## 스킬 세트 4

8회차 EX-2 · 전투 1 · 각성 영역

### 패시브

**점핑잭**: 받는 피해가 자신 최대 HP의

30%를 초과하지 않음.

**완고**: HP를 10% 잃을 때마다

받는 피해 5% 감소.

### 주문

**생각 용해 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[부식\] 상태 부여, 턴 종료 시마다 현재 HP 15%의 고정피해를 받음, 받는 피해는 사용자 최대 HP의 15%보다 높지 않음

**생각 용해 · 2단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상에게 3턴간 \[부식\] 상태 부여, 턴 종료 시마다 현재 HP 20%의 고정피해를 받음, 받는 피해는 사용자 최대 HP의 20%보다 높지 않음

**마음 엿보기 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**마음 엿보기 · 2단계**: 광역 공격, 적군 2명에게 225%의

정신 피해를 줌.

### 최종 술식

**해피 할로윈**: 광역 공격, 모든 적군에게 260%의

정신 피해를 줌. 자신의 HP가 50%

보다 높을 경우, 130%의 추가 정신

피해를 줌.

## 상태

- **부식**: 턴 종료 시 현재 HP에 따른 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Jackalope | 杰克巨兔 | 傑克巨兔 | 巨ウサギ・ジャック | 잭 래빗 |
