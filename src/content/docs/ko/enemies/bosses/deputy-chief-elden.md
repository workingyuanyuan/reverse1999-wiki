---
title: "엘든 부국장"
description: "엘든 부국장은 무의식 영역 및 각성 영역에 등장하며 현실 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "엘든 부국장의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Deputy Chief Elden"
  - "埃爾登警長"
  - "埃尔登警长"
  - "エルデン課長"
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
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 나무, 암석, 영혼 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 60회차 EX-5 · 전투 2 | 무의식 영역 | 나무 | 통찰III 10레벨 | 68,983 | 1 |
| 62회차 EX-5 · 전투 1 | 무의식 영역 | 암석 | 통찰III 10레벨 | 90,983 | 2 |
| 9회차 EX-4 · 전투 1 | 각성 영역 | 나무 | 통찰III 45레벨 | 952,698 | 1 |
| 13회차 EX-4 · 전투 2 | 각성 영역 | 영혼 | 통찰III 45레벨 | 952,005 | 3 |
| 16회차 EX-4 · 전투 1 | 각성 영역 | 암석 | 통찰III 45레벨 | 952,698 | 2 |
| 17회차 EX-3 · 전투 1 | 각성 영역 | 나무 | 통찰III 20레벨 | 502,698 | 1 |
| 19회차 EX-4 · 전투 2 | 각성 영역 | 나무 | 통찰III 45레벨 | 952,698 | 1 |
| 21회차 EX-4 · 전투 1 | 각성 영역 | 나무 | 통찰III 45레벨 | 952,698 | 1 |

## 소개

> ‘변장’에 반발하는 부국장.
>
> 축제의 화려한 의상 그리고 구경하러 온 부하들의 모습에, 일 처리가 막힘없던 부국장도 주춤할 수밖에 없었다.

## 스킬 세트 1

60회차 EX-5 · 전투 2 · 무의식 영역, 9회차 EX-4 · 전투 1 · 각성 영역, 17회차 EX-3 · 전투 1 · 각성 영역, 19회차 EX-4 · 전투 2 · 각성 영역, 21회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**보안 수칙**: 교차 엄호: 아군 행동 후 대상에게 \[견고\] 1스택 부여

### 주문

**동원령 · 1단계**: 광역 강화, 모든 아군이 \[동원령\] 상태 진입, 아군이 공격받은 후 아군 1명에게 랜덤으로 공격 주문을 사용하게 호령함, 1턴간 지속

**동원령 · 2단계**: 광역 강화, 모든 아군이 \[동원령\] 상태 진입, 아군이 공격받은 후 아군 1명에게 랜덤으로 공격 주문을 사용하게 호령함, 2턴간 지속

**전투 준비령 · 1단계**: 광역 강화, 다른 아군에게 \[추가 행동 피해 증가\] 3스택 부여

**전투 준비령 · 2단계**: 광역 강화, 다른 아군에게 \[추가 행동 피해 증가\] 5스택 부여

### 최종 술식

**경찰 기술 훈련**: 자기 강화, \[부국장의 명령\] 상태 진입, 자신 행동 후마다 다른 아군 1명에게 랜덤으로 공격 주문을 1회 사용하게 호령함, 2턴간 지속

## 스킬 세트 2

62회차 EX-5 · 전투 1 · 무의식 영역, 16회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**보안 수칙**: 교차 엄호: 아군 행동 후 대상에게 \[견고\] 1스택 부여

### 주문

**동원령 · 1단계**: 광역 강화, 모든 아군이 \[동원령\] 상태 진입, 아군이 공격받은 후 아군 1명에게 랜덤으로 공격 주문을 사용하게 호령함, 1턴간 지속

**동원령 · 2단계**: 광역 강화, 모든 아군이 \[동원령\] 상태 진입, 아군이 공격받은 후 아군 1명에게 랜덤으로 공격 주문을 사용하게 호령함, 2턴간 지속

**전투 준비령 · 1단계**: 광역 강화, 다른 아군에게 \[추가 행동 피해 증가\] 3스택 부여

**전투 준비령 · 2단계**: 광역 강화, 다른 아군에게 \[추가 행동 피해 증가\] 5스택 부여

### 최종 술식

**경찰 기술 훈련**: 자기 강화, \[부국장의 명령\] 상태 진입, 자신 행동 후마다 다른 아군 1명에게 랜덤으로 공격 주문을 1회 사용하게 호령함, 2턴간 지속

## 스킬 세트 3

13회차 EX-4 · 전투 2 · 각성 영역

### 패시브

**보안 수칙**: 교차 엄호: 아군 행동 후 대상에게 \[견고\] 1스택 부여

### 주문

**동원령 · 1단계**: 광역 강화, 모든 아군이 \[동원령\] 상태 진입, 아군이 공격받은 후 아군 1명에게 랜덤으로 공격 주문을 사용하게 호령함, 1턴간 지속

**동원령 · 2단계**: 광역 강화, 모든 아군이 \[동원령\] 상태 진입, 아군이 공격받은 후 아군 1명에게 랜덤으로 공격 주문을 사용하게 호령함, 2턴간 지속

**전투 준비령 · 1단계**: 광역 강화, 다른 아군에게 \[추가 행동 피해 증가\] 3스택 부여

**전투 준비령 · 2단계**: 광역 강화, 다른 아군에게 \[추가 행동 피해 증가\] 5스택 부여

### 최종 술식

**경찰 기술 훈련**: 자기 강화, \[부국장의 명령\] 상태 진입, 자신 행동 후마다 다른 아군 1명에게 랜덤으로 공격 주문을 1회 사용하게 호령함, 2턴간 지속

## 상태

- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **동원령**: 공격받은 후 엘든이 아군 1명에게 랜덤으로 일반 주문을 사용하게 호령함
- **추가 행동 피해 증가**: 추가 행동 시 피해 보너스 증가
- **부국장의 명령**: 자신 행동 후마다 랜덤 아군이 랜덤 마도술 1개 사용

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Deputy Chief Elden | 埃尔登警长 | 埃爾登警長 | エルデン課長 | 엘든 부국장 |
