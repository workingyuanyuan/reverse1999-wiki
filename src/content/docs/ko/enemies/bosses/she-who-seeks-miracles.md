---
title: "기적을 쫓는 소녀"
description: "기적을 쫓는 소녀는 무의식 영역에 등장하며 정신 피해를 주는 야수 및 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "기적을 쫓는 소녀의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "She Who Seeks Miracles"
  - "追尋神跡的少女"
  - "追寻神迹的少女"
  - "神跡を追い求める少女"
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
| 영감 | 야수, 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 48회차 EX-7 · 전투 2 | 무의식 영역 | 야수 | 통찰III 45레벨 | 264,638 | 1 |
| 60회차 EX-7 · 전투 2 | 무의식 영역 | 나무 | 통찰III 45레벨 | 304,638 | 2 |

## 소개

> 그녀의 꿈에는 여전히 동료가 공허에 빠지는 걸 가만히 지켜볼 수밖에 없는 나약한 자신이 나온다.
>
> 그리고 꿈에서 깨면 그녀의 발걸음은 한층 더 굳건해진다.

## 스킬 세트 1

48회차 EX-7 · 전투 2 · 무의식 영역

### 패시브

**기적의 추종**: 전투 진입 시 \[기적\] 10스택 획득. 턴 시작 시 자신이 \[기적의 추종\] 상태가 아니면 최종 술식 시전. \[기적의 추종\] 상태 시 최종 술식 공격을 누적 3회 받은 후 \[기적의 추종\] 해제, 자신은 1턴간 \[침체\]에 빠짐

### 주문

**진리의 밖 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×50%의 고정 피해를 줌

**운명의 지침 · 1단계**: 광역 공격, 2명의 적군에게 100%의 정신 피해를 줌. 이번 공격으로 목표에게 현재 HP 10%의 고정 피해를 줌

### 최종 술식

**나아간 구체화와 밝음**: 자기 강화, \[기적의 추종\] 상태 진입

## 스킬 세트 2

60회차 EX-7 · 전투 2 · 무의식 영역

### 패시브

**기적의 추종**: 전투 진입 시 \[기적\] 10스택 획득. 턴 시작 시 자신이 \[기적의 추종\] 상태가 아니면 최종 술식 시전. \[기적의 추종\] 상태 시 최종 술식 공격을 누적 3회 받은 후 \[기적의 추종\] 해제, 자신은 1턴간 \[침체\]에 빠짐

### 주문

**진리의 밖 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×50%의 고정 피해를 줌

**운명의 지침 · 1단계**: 광역 공격, 2명의 적군에게 100%의 정신 피해를 줌. 이번 공격으로 목표에게 현재 HP 10%의 고정 피해를 줌

### 최종 술식

**나아간 구체화와 밝음**: 자기 강화, \[기적의 추종\] 상태 진입

## 상태

- **기적**: 10/20/30스택 도달 후 \[출발\] \[여정\] \[권력\] 획득(해제 불가)
- **기적의 추종**: 받는 피해 30% 감소. 턴 시작 시 \[기적\] 5스택 획득. 턴 종료 시 주문 \[가시덤불과 경건의 길\] 시전
- **침체**: 행동 불가, 열정 획득 불가
- **출발**: 턴 시작 시 자신의 디버프 상태 해제. 다른 아군이 빈사 시 해당 아군의 최대 HP 50% 회복 후 \[기적\] 3스택 잃음
- **여정**: 공격받을 시 \[기적\] 스택당 피해 감면 2% 증가
- **권력**: 턴 시작 시 \[기적\] 5스택 소모, 모든 적군의 버프 상태 해제, 해당 적군은 최대 HP 30% 잃음
- **가시덤불과 경건의 길**: 광역 공격, 모든 적군에게 100%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×25% 및 현재 HP×5%의 고정 피해를 줌

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| She Who Seeks Miracles | 追寻神迹的少女 | 追尋神跡的少女 | 神跡を追い求める少女 | 기적을 쫓는 소녀 |
