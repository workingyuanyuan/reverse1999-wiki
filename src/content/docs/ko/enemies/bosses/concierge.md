---
title: "컨시어지"
description: "컨시어지는 1ST 및 각성 영역에 등장하며 현실 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "컨시어지의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Concierge"
  - "迎賓士"
  - "迎宾士"
  - "コンシェルジュ"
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
| 영감 | 야수, 암석, 지능, 천체, 영혼 |
| 피해 유형 | 현실 |
| 등장 챕터 | [1ST 우리들의 시대에](/ko/enemies/1st/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 1ST-15 | 스토리 모드 | 야수 | 15레벨 | 2,100 | 1 |
| 1ST-15 | 하드 모드 | 야수 | 28레벨 | 2,074 | 2 |
| 1회차 EX-2 · 전투 1 | 각성 영역 | 암석 | 통찰III 1레벨 | 78,248 | 3 |
| 3회차 EX-1 · 전투 2 | 각성 영역 | 지능 | 통찰II 35레벨 | 54,631 | 4 |
| 6회차 EX-3 · 전투 1 | 각성 영역 | 지능 | 통찰III 20레벨 | 156,846 | 4 |
| 11회차 EX-1 · 전투 2 | 각성 영역 | 천체 | 통찰II 35레벨 | 49,664 | 5 |
| 12회차 EX-1 · 전투 2 | 각성 영역 | 암석 | 통찰II 35레벨 | 55,624 | 3 |
| 13회차 EX-2 · 전투 2 | 각성 영역 | 영혼 | 통찰III 1레벨 | 78,248 | 6 |
| 16회차 EX-3 · 전투 1 | 각성 영역 | 암석 | 통찰III 20레벨 | 156,846 | 3 |

## 소개

> 재건의 손의 충직한 신도,
>
> 경호원이자 집사이며, 괴짜라는 별명이
>
> 어울리는 신사이다.

## 스킬 세트 1

1ST-15 · 스토리 모드

### 패시브

**차오르는 열정**: 턴 종료 시 모든 아군의 열정 +1

### 주문

**격앙된 박수 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**격앙된 박수 · 2단계**: 단일 공격, 250%의 현실 피해를 줌.

자신의 열정 +1

**조용한 포효 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**조용한 포효 · 2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

### 최종 술식

**검은 연출 개막**: 광역 공격, 모든 적군에게 270%의

현실 피해를 줌. 목표의 HP가 50%

보다 낮을 경우, 135%의 추가 현실

피해를 줌.

## 스킬 세트 2

1ST-15 · 하드 모드

### 패시브

**건조한 곡조**: 퇴장 시 열정이 가장 낮은 아군 캐릭터의 열정 +1

**차오르는 열정**: 턴 종료 시 모든 아군의 열정 +1

### 주문

**격앙된 박수 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**격앙된 박수 · 2단계**: 단일 공격, 250%의 현실 피해를 줌.

자신의 열정 +1

**조용한 포효 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**조용한 포효 · 2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

### 최종 술식

**검은 연출 개막**: 광역 공격, 모든 적군에게 270%의

현실 피해를 줌. 목표의 HP가 50%

보다 낮을 경우, 135%의 추가 현실

피해를 줌.

## 스킬 세트 3

1회차 EX-2 · 전투 1 · 각성 영역, 12회차 EX-1 · 전투 2 · 각성 영역, 16회차 EX-3 · 전투 1 · 각성 영역

### 패시브

**건조한 곡조**: 퇴장 시 열정이 가장 낮은 아군 캐릭터의 열정 +1

### 주문

**격앙된 박수 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**격앙된 박수 · 2단계**: 단일 공격, 250%의 현실 피해를 줌.

자신의 열정 +1

**조용한 포효 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**조용한 포효 · 2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

### 최종 술식

**검은 연출 개막**: 광역 공격, 모든 적군에게 270%의

현실 피해를 줌. 목표의 HP가 50%

보다 낮을 경우, 135%의 추가 현실

피해를 줌.

## 스킬 세트 4

3회차 EX-1 · 전투 2 · 각성 영역, 6회차 EX-3 · 전투 1 · 각성 영역

### 패시브

**건조한 곡조**: 퇴장 시 열정이 가장 낮은 아군 캐릭터의 열정 +1

### 주문

**격앙된 박수 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**격앙된 박수 · 2단계**: 단일 공격, 250%의 현실 피해를 줌.

자신의 열정 +1

**조용한 포효 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**조용한 포효 · 2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

### 최종 술식

**검은 연출 개막**: 광역 공격, 모든 적군에게 270%의

현실 피해를 줌. 목표의 HP가 50%

보다 낮을 경우, 135%의 추가 현실

피해를 줌.

## 스킬 세트 5

11회차 EX-1 · 전투 2 · 각성 영역

### 패시브

**건조한 곡조**: 퇴장 시 열정이 가장 낮은 아군 캐릭터의 열정 +1

### 주문

**격앙된 박수 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**격앙된 박수 · 2단계**: 단일 공격, 250%의 현실 피해를 줌.

자신의 열정 +1

**조용한 포효 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**조용한 포효 · 2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

### 최종 술식

**검은 연출 개막**: 광역 공격, 모든 적군에게 270%의

현실 피해를 줌. 목표의 HP가 50%

보다 낮을 경우, 135%의 추가 현실

피해를 줌.

## 스킬 세트 6

13회차 EX-2 · 전투 2 · 각성 영역

### 패시브

**건조한 곡조**: 퇴장 시 열정이 가장 낮은 아군 캐릭터의 열정 +1

### 주문

**격앙된 박수 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**격앙된 박수 · 2단계**: 단일 공격, 250%의 현실 피해를 줌.

자신의 열정 +1

**조용한 포효 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**조용한 포효 · 2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

### 최종 술식

**검은 연출 개막**: 광역 공격, 모든 적군에게 270%의

현실 피해를 줌. 목표의 HP가 50%

보다 낮을 경우, 135%의 추가 현실

피해를 줌.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Concierge | 迎宾士 | 迎賓士 | コンシェルジュ | 컨시어지 |
