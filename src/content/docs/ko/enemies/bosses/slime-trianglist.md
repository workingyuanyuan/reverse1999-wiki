---
title: "슬라임 퍼커셔니스트"
description: "슬라임 퍼커셔니스트는 2ND 및 각성 영역에 등장하며 정신 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "슬라임 퍼커셔니스트의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Slime Trianglist"
  - "黑膿敲擊手"
  - "黑脓敲击手"
  - "スライムトライアングルリスト"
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
| 영감 | 영혼, 지능, 암석, 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [2ND 밤은 부드러워라](/ko/enemies/2nd/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 2ND-08 | 스토리 모드 | 영혼 | 25레벨 | 5,011 | 1 |
| 2ND-08 | 하드 모드 | 영혼 | 통찰I 10레벨 | 8,739 | 2 |
| 5회차 EX-4 · 전투 1 | 각성 영역 | 지능 | 통찰III 45레벨 | 249,508 | 3 |
| 6회차 EX-4 · 전투 1 | 각성 영역 | 지능 | 통찰III 45레벨 | 233,914 | 3 |
| 17회차 EX-4 · 전투 2 | 각성 영역 | 암석 | 통찰III 45레벨 | 303,914 | 4 |
| 18회차 EX-3 · 전투 1 | 각성 영역 | 암석 | 통찰III 20레벨 | 153,914 | 4 |
| 22회차 EX-4 · 전투 1 | 각성 영역 | 나무 | 통찰III 45레벨 | 309,508 | — |

## 소개

> 재건의 손의 충직한 신도,
>
> 폭풍우가 내릴 때면 재건의 신도들도 자신이
>
> 더 이상 과거의 자신이 아니라는 사실을
>
> 알게 될 것이다.

## 스킬 세트 1

2ND-08 · 스토리 모드

### 패시브

**용해와 재생**: 턴 종료 시 HP가 50%보다 높을 경우,

현재 HP의 20% 잃음. HP가 50%보다

낮을 경우 잃은 HP의 10% 회복.

**술식의 여파Ⅱ**: 최종 술식 시전 후 자신에게 \[견고\]

2스택 부여.

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**신묘한 메아리 · 1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**날카로운 연주 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

### 최종 술식

**우둔한 자의 소나타**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 스킬 세트 2

2ND-08 · 하드 모드

### 패시브

**용해와 재생**: 턴 종료 시 HP가 50%보다 높을 경우,

현재 HP의 20% 잃음. HP가 50%보다

낮을 경우 잃은 HP의 10% 회복.

**술식의 여파Ⅱ**: 최종 술식 시전 후 자신에게 \[견고\]

2스택 부여.

**연속 행동Ⅱ**: 행동 횟수 +2

### 주문

**신묘한 메아리 · 1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**날카로운 연주 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

### 최종 술식

**우둔한 자의 소나타**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 스킬 세트 3

5회차 EX-4 · 전투 1 · 각성 영역, 6회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**용해와 재생**: 턴 종료 시 HP가 50%보다 높을 경우,

현재 HP의 20% 잃음. HP가 50%보다

낮을 경우 잃은 HP의 10% 회복.

**술식의 여파Ⅱ**: 최종 술식 시전 후 자신에게 \[견고\]

2스택 부여.

### 주문

**신묘한 메아리 · 1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**날카로운 연주 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

### 최종 술식

**우둔한 자의 소나타**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 스킬 세트 4

17회차 EX-4 · 전투 2 · 각성 영역, 18회차 EX-3 · 전투 1 · 각성 영역

### 패시브

**용해와 재생**: 턴 종료 시 HP가 50%보다 높을 경우,

현재 HP의 20% 잃음. HP가 50%보다

낮을 경우 잃은 HP의 10% 회복.

**술식의 여파Ⅱ**: 최종 술식 시전 후 자신에게 \[견고\]

2스택 부여.

### 주문

**신묘한 메아리 · 1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**날카로운 연주 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

### 최종 술식

**우둔한 자의 소나타**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 상태

- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Slime Trianglist | 黑脓敲击手 | 黑膿敲擊手 | スライムトライアングルリスト | 슬라임 퍼커셔니스트 |
