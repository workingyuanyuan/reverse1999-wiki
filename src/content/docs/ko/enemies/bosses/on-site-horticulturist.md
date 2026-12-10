---
title: "장내 원예사"
description: "장내 원예사는 무의식 영역에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "On-Site Horticulturist"
  - "場內園藝師"
  - "场内园艺师"
  - "会場の園芸師"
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
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 56회차 EX-7 · 전투 1 | 무의식 영역 | 통찰III 45레벨 | 588,085 |

## 소개

> 현장의 아름다움을 담당하는 여성.
>
> 운동선수의 부상과 운동장 파손이 모종의 연관성이 있기 때문에, 그녀는 더 빠른 업무 처리를 위해 의료 텐트에 앉아 있기로 했다.

## 스킬

### 패시브

**아름다운 나무**: 자신이 \[속성 증가\] \[버프 상태\] 중일 시 주는 피해 20% 증가.

**멈추지 않는 열정**: 자신이 최종 술식에 필요한 열정 -2 획득

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**숲의 바람 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**숲의 바람 · 2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[석화\] 상태 부여.

**새하얀 이슬 · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

**새하얀 이슬 · 2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

### 최종 술식

**숲에 내려앉은 침묵**: 광역 공격, 모든 적군에게 400%의 정신 피해를 줌. 명중 시 주 목표에게 1턴간 \[석화\] 상태 부여.

## 상태

- **석화**: 행동 불가, 현실 피해 공격을 받은 후 해제.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| On-Site Horticulturist | 场内园艺师 | 場內園藝師 | 会場の園芸師 | 장내 원예사 |
