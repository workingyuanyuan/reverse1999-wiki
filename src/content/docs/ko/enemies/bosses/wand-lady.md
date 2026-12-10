---
title: "미스 문완드"
description: "미스 문완드는 1ST, 무의식 영역 및 각성 영역에 등장하며 정신 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "미스 문완드의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Wand Lady"
  - "月杖女士"
  - "レディ・ワンド"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekWalk_2HeartResultView.lua(각성 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 나무, 야수, 암석 |
| 피해 유형 | 정신 |
| 등장 챕터 | [1ST 우리들의 시대에](/ko/enemies/1st/), [무의식 영역](/ko/enemies/limbo/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 1ST-16 | 스토리 모드 | 나무 | 18레벨 | 8,010 | 1 |
| 1ST-16 | 하드 모드 | 나무 | 30레벨 | 10,998 | 2 |
| 25회차 EX-6 · 전투 1 | 무의식 영역 | 야수 | 통찰III 20레벨 | 201,085 | 3 |
| 26회차 EX-6 · 전투 1 | 무의식 영역 | 야수 | 통찰III 20레벨 | 201,085 | 3 |
| 1회차 EX-3 · 전투 2 | 각성 영역 | 암석 | 통찰III 20레벨 | 87,136 | 4 |
| 11회차 EX-4 · 전투 1 | 각성 영역 | 나무 | 통찰III 45레벨 | 367,553 | 5 |

## 소개

> 초승달 완드를 들고 있는 여성,
>
> 그녀가 지나가는 곳은 숲과 덩굴로 뒤덮인다.

## 스킬 세트 1

1ST-16 · 스토리 모드

### 패시브

**침묵 도래**: 주기적으로 랜덤 단일 적군을 석화.

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**바람이 멈추는 곳 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**바람이 멈추는 곳 · 2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[석화\] 상태 부여.

**나무가 자라는 곳 · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

**나무가 자라는 곳 · 2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

### 최종 술식

**월하의 소란**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 스킬 세트 2

1ST-16 · 하드 모드

### 패시브

**침묵 도래**: 주기적으로 랜덤 단일 적군을 석화.

**격앙된 기세Ⅰ**: 턴 시작 시 공격, 주는 피해 1% 증가

(효과 중첩 가능)

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**바람이 멈추는 곳 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**바람이 멈추는 곳 · 2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[석화\] 상태 부여.

**나무가 자라는 곳 · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

**나무가 자라는 곳 · 2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

### 최종 술식

**월하의 소란**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 스킬 세트 3

25회차 EX-6 · 전투 1 · 무의식 영역, 26회차 EX-6 · 전투 1 · 무의식 영역

### 패시브

**가시 돋친 말**: 공격받은 후 자신 공격×50%의 고정 피해 반사.

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**바람이 멈추는 곳 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**바람이 멈추는 곳 · 2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[석화\] 상태 부여.

**나무가 자라는 곳 · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

**나무가 자라는 곳 · 2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

### 최종 술식

**월하의 소란**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 스킬 세트 4

1회차 EX-3 · 전투 2 · 각성 영역

### 패시브

**침묵 도래**: 주기적으로 랜덤 단일 적군을 석화.

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**바람이 멈추는 곳 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**바람이 멈추는 곳 · 2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[석화\] 상태 부여.

**나무가 자라는 곳 · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

**나무가 자라는 곳 · 2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

### 최종 술식

**월하의 소란**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 스킬 세트 5

11회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**침묵 도래**: 주기적으로 랜덤 단일 적군을 석화.

**격앙된 기세Ⅰ**: 턴 시작 시 공격, 주는 피해 1% 증가

(효과 중첩 가능)

### 주문

**바람이 멈추는 곳 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**바람이 멈추는 곳 · 2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[석화\] 상태 부여.

**나무가 자라는 곳 · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

**나무가 자라는 곳 · 2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 자신이 주는 피해

×20%의 HP 회복.

### 최종 술식

**월하의 소란**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.
- **석화**: 행동 불가, 현실 피해 공격을 받은 후 해제.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Wand Lady | 月杖女士 | 月杖女士 | レディ・ワンド | 미스 문완드 |
