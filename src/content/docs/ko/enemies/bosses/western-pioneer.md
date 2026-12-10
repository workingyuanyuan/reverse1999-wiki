---
title: "서부 개척자"
description: "서부 개척자는 무의식 영역에 등장하며 현실 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Western Pioneer"
  - "西部開拓者"
  - "西部开拓者"
  - "西部の開拓者"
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
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 53회차 EX-5 · 전투 1 | 무의식 영역 | 통찰III 10레벨 | 28,771 |

## 소개

> 모험 정신이 강한 개척자.
>
> 그녀가 도착하기 전까지 여기는 황량한 사막이 끝없이 펼쳐지고 인적이 드문 곳이었다.

## 스킬

### 패시브

**백안의 기적**: 턴 종료 시 \[백안\]이 3스택일 경우, 3스택을 소모하여 즉시 최종 술식 1회 시전(턴당 최대 1회 발동). 아군 퇴장 시 \[백안\] 3스택 획득

**황야의 호기**: 공격받은 후 자신의 1단계 주문을 시전해 반격(턴당 최대 2회 발동)

**파열탄**: 명중 후 목표에게 랜덤으로 \[상태 이상 집합\] 중 1가지 부여, 2턴간 지속

### 주문

**산탄 폭죽 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 모든 아군이 \[연무 속성 집합\] 중 1종 상태 획득, 자신은 \[백안\] 1스택 획득

**날카로운 눈빛 · 1단계**: 단일 약화, 목표에게 2턴간 \[디버프 집합\] 부여. \[무장 해제\] 중 2종 상태 획득, 2턴간 지속

### 최종 술식

**단서의 힘**: 단일 공격, 500%의 현실 피해를 줌, 모든 아군이 \[연무 속성 집합\] 중 2종 상태 획득, 모든 적군이 \[디버프 집합\] 중 2종 상태 획득, 2턴간 지속

## 상태

- **백안**: 턴 종료 시 3스택일 경우 즉시 최종 술식 시전
- **상태 이상 집합**: \[상처\], \[오염\], \[중독\], \[부식\], \[출혈\] 총 5종 효과(보유하지 않은 효과 우선 부여)
- **연무 속성 집합**: HP, 치명타 기술 외의 모든 속성 증가 효과
- **디버프 집합**: 치명타 방어 -30%, 현실 방어 -20%, 정신 방어 -20%, \[실명\], \[흐림\], \[열상Ⅰ\] 총 6종 효과(보유하지 않은 효과 우선 부여)
- **무장 해제**: 공격 유형 일반 주문 사용 불가.
- **상처**: 공격받을 시 추가로 자신 공격×20%의 고정 피해를 받음.
- **오염**: 행동 후 사용자 공격×20%의 고정 피해를 받음(중첩 가능)
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **부식**: 턴 종료 시 현재 HP에 따른 고정 피해를 받음.
- **출혈**: 행동 후 사용자 공격×100%의 고정 피해를 받음.
- **실명**: 단일 공격 시 피해 보너스 -30%
- **흐림**: 광역 공격 시 피해 보너스 -30%
- **열상Ⅰ**: 공격받을 시 추가로 사용자 공격×20%의 고정 피해를 받음

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Western Pioneer | 西部开拓者 | 西部開拓者 | 西部の開拓者 | 서부 개척자 |
