---
title: "응축된 오염물질"
description: "응축된 오염물질은 무의식 영역에 등장하며 정신 피해를 주는 암석 및 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "응축된 오염물질의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Aggregated Filth"
  - "聚合的穢與濁"
  - "聚合的秽与浊"
  - "集合した穢れと汚れ"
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
| 영감 | 암석, 천체 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 43회차 EX-7 · 전투 2 | 무의식 영역 | 암석 | 통찰III 45레벨 | 190,597 | 1 |
| 55회차 EX-7 · 전투 2 | 무의식 영역 | 천체 | 통찰III 45레벨 | 147,021 | 2 |
| 59회차 EX-6 · 전투 2 | 무의식 영역 | 암석 | 통찰III 20레벨 | 190,597 | 1 |

## 소개

> 안개 도시의 연기 속에서 변이한 ‘시어로스’ 개체.
>
> 새까만 매연을 안식처로 여기며, 유황이 섞인 짙은 안개를 낙원으로 여긴다. 연기 높은 곳에서 떠다니며 모든 생물의 입과 코를 스치고 지나간다.

## 스킬 세트 1

43회차 EX-7 · 전투 2 · 무의식 영역, 59회차 EX-6 · 전투 2 · 무의식 영역

### 패시브

**매연 응축**: 행동 횟수 +2

**이동식 난로Ⅲ**: 턴 종료 시 모든 아군과 적군에게 \[중독\] 1개 부여. 중독 피해 30% 증가

### 주문

**안개 속 질주 · 1단계**: 단일 공격, 100%의 정신 피해를 줌, 목표에게 \[중독\] 1개 부여

**안개 속 질주 · 2단계**: 단일 공격, 140%의 정신 피해를 줌, 목표에게 \[중독\] 1개 부여

**휘날리는 먼지 · 1단계**: 광역 공격, 모든 적군에게 70%의 정신 피해를 줌, 목표에게 \[중독\] 1개 부여

**휘날리는 먼지 · 2단계**: 광역 공격, 모든 적군에게 100%의 정신 피해를 줌. 목표에게 \[중독\] 1개 부여

### 최종 술식

**햇빛 포식자**: 광역 공격, 모든 적군에게 100%의 정신 피해를 줌, 공격 후 모든 아군과 적군의 \[중독\] 상태 즉시 결산, 목표에게 \[중독\] 1개 부여

## 스킬 세트 2

55회차 EX-7 · 전투 2 · 무의식 영역

### 패시브

**누적성**: 공격 후 목표에게 \[오염\] 1개 부여

**이동식 난로Ⅲ**: 턴 종료 시 모든 아군과 적군에게 \[중독\] 1개 부여. 중독 피해 30% 증가

**매연 응축**: 행동 횟수 +2

### 주문

**안개 속 질주 · 1단계**: 단일 공격, 100%의 정신 피해를 줌, 목표에게 \[중독\] 1개 부여

**안개 속 질주 · 2단계**: 단일 공격, 140%의 정신 피해를 줌, 목표에게 \[중독\] 1개 부여

**휘날리는 먼지 · 1단계**: 광역 공격, 모든 적군에게 70%의 정신 피해를 줌, 목표에게 \[중독\] 1개 부여

**휘날리는 먼지 · 2단계**: 광역 공격, 모든 적군에게 100%의 정신 피해를 줌. 목표에게 \[중독\] 1개 부여

### 최종 술식

**햇빛 포식자**: 광역 공격, 모든 적군에게 100%의 정신 피해를 줌, 공격 후 모든 아군과 적군의 \[중독\] 상태 즉시 결산, 목표에게 \[중독\] 1개 부여

## 상태

- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **오염**: 행동 후 사용자 공격×20%의 고정 피해를 받음(중첩 가능)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Aggregated Filth | 聚合的秽与浊 | 聚合的穢與濁 | 集合した穢れと汚れ | 응축된 오염물질 |
