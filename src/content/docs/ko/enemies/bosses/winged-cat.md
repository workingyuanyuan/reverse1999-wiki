---
title: "엔젤캣"
description: "엔젤캣은 1ST 및 각성 영역에 등장하며 정신 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "엔젤캣의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Winged Cat"
  - "天使貓"
  - "天使猫"
  - "エンジェルキャット"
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
| 영감 | 영혼, 천체, 야수 |
| 피해 유형 | 정신 |
| 등장 챕터 | [1ST 우리들의 시대에](/ko/enemies/1st/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 1ST-11 | 스토리 모드 | 영혼 | 9레벨 | 1,887 | 1 |
| 1ST-11 | 하드 모드 | 영혼 | 25레벨 | 2,612 | 2 |
| 1회차 EX-1 · 전투 1 | 각성 영역 | 천체 | 통찰II 35레벨 | 55,183 | 3 |
| 8회차 EX-2 · 전투 1 | 각성 영역 | 야수 | 통찰III 1레벨 | 80,425 | 4 |
| 12회차 EX-1 · 전투 1 | 각성 영역 | 천체 | 통찰II 35레벨 | 55,183 | 5 |

## 소개

> 날개와 다섯 번째 다리를 지닌
>
> 살쾡이 모습의 미스테리한 생물,
>
> 그에게 이름을 지어준 이는 녀석이
>
> 착하고 친절하고 아름다운 모습으로
>
> 자라길 바랐을 것이다.
>
> 하지만 아쉽게도 그 바람은 이루어지지 않았다.

## 스킬 세트 1

1ST-11 · 스토리 모드

### 주문

**생각 짜내기 · 1단계**: 단일 공격, 180%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 60%의 추가 정신 피해를 줌.

**생각 짜내기 · 2단계**: 단일 공격, 270%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 90%의 추가 정신 피해를 줌.

**뒤집힌 마음 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**뒤집힌 마음 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**나약한 정신**: 광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 주 목표가 명중당할 시 2턴간 \[봉인\] 상태 부여

## 스킬 세트 2

1ST-11 · 하드 모드

### 패시브

**완고**: HP를 10% 잃을 때마다

받는 피해 5% 감소.

### 주문

**생각 짜내기 · 1단계**: 단일 공격, 180%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 60%의 추가 정신 피해를 줌.

**생각 짜내기 · 2단계**: 단일 공격, 270%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 90%의 추가 정신 피해를 줌.

**뒤집힌 마음 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**뒤집힌 마음 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**나약한 정신**: 광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 주 목표가 명중당할 시 2턴간 \[봉인\] 상태 부여

## 스킬 세트 3

1회차 EX-1 · 전투 1 · 각성 영역

### 패시브

**완고**: HP를 10% 잃을 때마다

받는 피해 5% 감소.

### 주문

**생각 짜내기 · 1단계**: 단일 공격, 180%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 60%의 추가 정신 피해를 줌.

**생각 짜내기 · 2단계**: 단일 공격, 270%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 90%의 추가 정신 피해를 줌.

**뒤집힌 마음 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**뒤집힌 마음 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**나약한 정신**: 광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 주 목표가 명중당할 시 2턴간 \[봉인\] 상태 부여

## 스킬 세트 4

8회차 EX-2 · 전투 1 · 각성 영역

### 패시브

**완고**: HP를 10% 잃을 때마다

받는 피해 5% 감소.

**차오르는 열정**: 턴 종료 시 모든 아군의 열정 +1

### 주문

**생각 짜내기 · 1단계**: 단일 공격, 180%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 60%의 추가 정신 피해를 줌.

**생각 짜내기 · 2단계**: 단일 공격, 270%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 90%의 추가 정신 피해를 줌.

**뒤집힌 마음 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**뒤집힌 마음 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**나약한 정신**: 광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 주 목표가 명중당할 시 2턴간 \[봉인\] 상태 부여

## 스킬 세트 5

12회차 EX-1 · 전투 1 · 각성 영역

### 패시브

**완고**: HP를 10% 잃을 때마다

받는 피해 5% 감소.

**차오르는 열정**: 턴 종료 시 모든 아군의 열정 +1

### 주문

**생각 짜내기 · 1단계**: 단일 공격, 180%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 60%의 추가 정신 피해를 줌.

**생각 짜내기 · 2단계**: 단일 공격, 270%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 90%의 추가 정신 피해를 줌.

**뒤집힌 마음 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**뒤집힌 마음 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**나약한 정신**: 광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 주 목표가 명중당할 시 2턴간 \[봉인\] 상태 부여

## 상태

- **봉인**: 최종 술식 사용 불가.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Winged Cat | 天使猫 | 天使貓 | エンジェルキャット | 엔젤캣 |
