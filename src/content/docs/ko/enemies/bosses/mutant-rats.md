---
title: "변이 쥐 떼"
description: "변이 쥐 떼는 각성 영역에 등장하며 현실 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "변이 쥐 떼의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Mutant Rats"
  - "變異鼠群"
  - "变异鼠群"
  - "ミュータントネズミの群れ"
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
| 영감 | 지능, 영혼, 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 4회차 EX-3 · 전투 1 | 각성 영역 | 지능 | 통찰III 20레벨 | 121,056 | 1 |
| 14회차 EX-3 · 전투 2 | 각성 영역 | 영혼 | 통찰III 20레벨 | 154,682 | 2 |
| 22회차 EX-3 · 전투 1 | 각성 영역 | 나무 | 통찰III 20레벨 | 181,056 | — |

## 소개

> 무리 지은 쥐 떼, 다른 것들도 섞여 있다.
>
> 꼬리로 매듭을 짓는 건 본래 어둠 속 유랑자들의 학문이다. 하지만 모든 일에는 예외가 있는 법, 이는 학습과는 아무런 관련이 없다.

## 스킬 세트 1

4회차 EX-3 · 전투 1 · 각성 영역

### 패시브

**독성의 병리**: 공격 명중 시 목표에게 1턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌. 퇴장 시 모든 적군의 \[중독\] 상태 정화

**만연한 독성**: 부여한 \[중독\] 상태 1턴 연장.

### 주문

**유해 경질 · 1단계**: 단일 공격, 100%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×40%의 고정 피해를 줌.

**유해 경질 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 대상에게 3턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×40%의 고정 피해를 줌.

**본능적 행동 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

**본능적 행동 · 2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

### 최종 술식

**정화의 움직임**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. 명중 시 목표가 \[중독\] 상태인 경우, 1턴 연장.

## 스킬 세트 2

14회차 EX-3 · 전투 2 · 각성 영역

### 패시브

**독성의 병리**: 공격 명중 시 목표에게 1턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌. 퇴장 시 모든 적군의 \[중독\] 상태 정화

**만연한 독성**: 부여한 \[중독\] 상태 1턴 연장.

### 주문

**유해 경질 · 1단계**: 단일 공격, 100%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×40%의 고정 피해를 줌.

**유해 경질 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 대상에게 3턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×40%의 고정 피해를 줌.

**본능적 행동 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

**본능적 행동 · 2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

### 최종 술식

**정화의 움직임**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. 명중 시 목표가 \[중독\] 상태인 경우, 1턴 연장.

## 상태

- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Mutant Rats | 变异鼠群 | 變異鼠群 | ミュータントネズミの群れ | 변이 쥐 떼 |
