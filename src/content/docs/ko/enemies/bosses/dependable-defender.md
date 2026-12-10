---
title: "착실한 방위군"
description: "착실한 방위군은 각성 영역에 등장하며 현실 피해를 주는 야수 및 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "착실한 방위군의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Dependable Defender"
  - "踏實的防衛者"
  - "踏实的防卫者"
  - "着実な防衛者"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekWalk_2HeartResultView.lua(각성 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 야수, 암석 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 5회차 EX-2 · 전투 1 | 각성 영역 | 야수 | 통찰III 1레벨 | 84,487 | 1 |
| 6회차 EX-2 · 전투 2 | 각성 영역 | 야수 | 통찰III 1레벨 | 78,854 | 1 |
| 17회차 EX-2 · 전투 2 | 각성 영역 | 암석 | 통찰III 1레벨 | 78,854 | 2 |
| 18회차 EX-1 · 전투 1 | 각성 영역 | 암석 | 통찰II 35레벨 | 58,752 | 2 |
| 19회차 EX-2 · 전투 1 | 각성 영역 | 야수 | 통찰III 1레벨 | 84,487 | 1 |
| 21회차 EX-2 · 전투 2 | 각성 영역 | 암석 | 통찰III 1레벨 | 78,854 | 2 |

## 소개

> 재단 순찰 방위군,
>
> 전문적인 내부 직원이다.
>
> 그의 어머니는 분명 아이의
>
> 아름다운 미래를 꿈꿔 왔을 것이다.
>
> 물론 헛된 꿈이 되었지만 말이다.

## 스킬 세트 1

5회차 EX-2 · 전투 1 · 각성 영역, 6회차 EX-2 · 전투 2 · 각성 영역, 19회차 EX-2 · 전투 1 · 각성 영역

### 패시브

**번영의 순서**: 퇴장 시 다른 아군에게 \[견고\] 1스택 부여.

### 주문

**뚝심 · 1단계**: 단일 공격, 100%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×40%의 고정 피해를 줌.

**뚝심 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 대상에게 3턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×40%의 고정 피해를 줌.

**행렬 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

**행렬 · 2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

### 최종 술식

**휴대용 전자탄**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 대상의 현실 방어, 정신 방어 25% 감소, 2턴간 지속.

## 스킬 세트 2

17회차 EX-2 · 전투 2 · 각성 영역, 18회차 EX-1 · 전투 1 · 각성 영역, 21회차 EX-2 · 전투 2 · 각성 영역

### 패시브

**번영의 순서**: 퇴장 시 다른 아군에게 \[견고\] 1스택 부여.

### 주문

**뚝심 · 1단계**: 단일 공격, 100%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×40%의 고정 피해를 줌.

**뚝심 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 대상에게 3턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×40%의 고정 피해를 줌.

**행렬 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

**행렬 · 2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

### 최종 술식

**휴대용 전자탄**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 대상의 현실 방어, 정신 방어 25% 감소, 2턴간 지속.

## 상태

- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Dependable Defender | 踏实的防卫者 | 踏實的防衛者 | 着実な防衛者 | 착실한 방위군 |
