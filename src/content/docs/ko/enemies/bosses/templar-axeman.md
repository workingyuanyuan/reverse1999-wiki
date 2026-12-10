---
title: "템플 기사단·도끼병"
description: "템플 기사단·도끼병은 각성 영역에 등장하며 현실 피해를 주는 암석 및 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "템플 기사단·도끼병의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Templar Axeman"
  - "聖殿騎士·斧兵"
  - "圣殿骑士·斧兵"
  - "テンプル騎士・斧兵"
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
| 영감 | 암석, 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 7회차 EX-4 · 전투 1 | 각성 영역 | 암석 | 통찰III 45레벨 | 192,015 | 1 |
| 7회차 EX-4 · 전투 2 | 각성 영역 | 천체 | 통찰III 45레벨 | 523,122 | 2 |

## 소개

> 템플 기사단의 도끼병. 폭력이 필요한 정의가 있는 것처럼 피를 적셔야 하는 도끼가 있다.

## 스킬 세트 1

7회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**성직자의 특권**: 전투 진입 및 2턴 시작 시마다 자신의 HP가 50%보다 높을 경우 현실, 정신 방어 50% 증가, 2턴간 지속

자신의 HP가 50%보다 낮을 경우 자신의 \[속성 증가\] 1종 제거, \[목격\] 최대치까지 증가

**신앙의 협력**: 다른 아군이 공격받을 시 받은 피해의 50%를 자신이 부담

**차징**: \[목격\] 최대치 도달 시 자신이 \[차징\] 상태에 진입, 2턴간 지속. \[차징\] 상태 해제 시 \[목격\] 초기화

**목격**: \[암살\] 공격을 받을 시 받는 최종 피해 50% 증가

턴마다 목격 증가

목격이 없거나 목격이 낮을 시 모든 공격에 \[암살\] 발동 가능.

목격이 중간 혹은 높을 시 받는 피해 30% 감소.

목격이 높을 시 최대 HP×30%의 \[보호막\] 획득, \[보호막\]이 파괴된 후 목격 초기화

### 주문

**방위 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. 자신의 HP가 50% 초과한 경우, 1턴간 \[도발\] 획득

**방위 · 2단계**: 단일 공격, 300%의 현실 피해를 줌. 자신의 HP가 50% 초과한 경우, 1턴간 \[도발\] 획득

**경계 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 자신의 \[목격\] 증가

**경계 · 2단계**: 단일 공격, 300%의 현실 피해를 줌, 자신의 \[목격\] 증가

### 최종 술식

**조종자의 심판**: 단일 공격, 300%의 현실 피해를 줌, 자신의 받는 피해 50% 감소, 2턴간 지속

## 스킬 세트 2

7회차 EX-4 · 전투 2 · 각성 영역

### 패시브

**성직자의 특권**: 전투 진입 및 2턴 시작 시마다 자신의 HP가 50%보다 높을 경우 현실, 정신 방어 50% 증가, 2턴간 지속

자신의 HP가 50%보다 낮을 경우 자신의 \[속성 증가\] 1종 제거, \[목격\] 최대치까지 증가

**신앙의 협력**: 다른 아군이 공격받을 시 받은 피해의 50%를 자신이 부담

**차징**: \[목격\] 최대치 도달 시 자신이 \[차징\] 상태에 진입, 2턴간 지속. \[차징\] 상태 해제 시 \[목격\] 초기화

**목격**: \[암살\] 공격을 받을 시 받는 최종 피해 50% 증가

턴마다 목격 증가

목격이 없거나 목격이 낮을 시 모든 공격에 \[암살\] 발동 가능.

목격이 중간 혹은 높을 시 받는 피해 30% 감소.

목격이 높을 시 최대 HP×30%의 \[보호막\] 획득, \[보호막\]이 파괴된 후 목격 초기화

### 주문

**방위 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. 자신의 HP가 50% 초과한 경우, 1턴간 \[도발\] 획득

**방위 · 2단계**: 단일 공격, 300%의 현실 피해를 줌. 자신의 HP가 50% 초과한 경우, 1턴간 \[도발\] 획득

**경계 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 자신의 \[목격\] 증가

**경계 · 2단계**: 단일 공격, 300%의 현실 피해를 줌, 자신의 \[목격\] 증가

### 최종 술식

**조종자의 심판**: 단일 공격, 300%의 현실 피해를 줌, 자신의 받는 피해 50% 감소, 2턴간 지속

## 상태

- **목격**: \[암살\] 공격을 받을 시 받는 피해 50% 증가

  목격이 없거나 목격이 낮을 시 모든 공격에 \[암살\] 발동 가능

  목격이 중간 혹은 높을 시 받는 피해 30% 감소

  목격이 높을 시 최대 HP×30%의 \[보호막\] 획득, \[보호막\]이 파괴된 후 목격 초기화
- **차징**: 주문 사용 불가, 음송 종료 후 랜덤 적군에게 목표 최대 HPx20%의 현실 피해를 줌. 음송 1턴 지속할 때마다 음송 종료 시 추가로 목표 최대 HPx10%의 현실 피해를 줌(2회 암살 공격을 받은 후 제거)
- **암살**: 공격 목표와의 치명타 기술 차이 100당 이번 공격으로 주는 최종 피해 추가로 5% 증가
- **보호막**: 지속시간 동안 피해 1회 방어.
- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Templar Axeman | 圣殿骑士·斧兵 | 聖殿騎士·斧兵 | テンプル騎士・斧兵 | 템플 기사단·도끼병 |
