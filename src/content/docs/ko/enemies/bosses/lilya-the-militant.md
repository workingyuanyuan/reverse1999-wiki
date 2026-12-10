---
title: "의기양양·릴리아"
description: "의기양양·릴리아는 3RD 및 무의식 영역에 등장하며 현실 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "의기양양·릴리아의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Lilya the Militant"
  - "振奮激昂·紅弩箭"
  - "振奋激昂·红弩箭"
  - "戦意高揚・リーリャ"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 천체, 야수, 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [3RD 아무것도 아닌 이야기](/ko/enemies/3rd/), [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 3RD-15 | 스토리 모드 | 천체 | 통찰I 30레벨 | 15,563 | 1 |
| 3RD-15 | 하드 모드 | 천체 | 통찰I 40레벨 | 20,416 | 1 |
| 31회차 EX-6 · 전투 1 | 무의식 영역 | 야수 | 통찰III 20레벨 | 133,277 | 2 |
| 32회차 EX-6 · 전투 1 | 무의식 영역 | 야수 | 통찰III 20레벨 | 133,277 | 2 |
| 35회차 EX-6 · 전투 2 | 무의식 영역 | 나무 | 통찰III 20레벨 | 158,243 | 3 |
| 36회차 EX-6 · 전투 2 | 무의식 영역 | 천체 | 통찰III 20레벨 | 158,243 | 1 |
| 58회차 EX-5 · 전투 2 | 무의식 영역 | 나무 | 통찰III 10레벨 | 65,705 | 3 |

## 소개

> 그녀에게 이건 최고의 장난감이다.
>
> '재단의 고집불통들도 전혀 쓸모없는 건 아닌 모양이야!', 이는 굉장히 드문 평가이다.

## 스킬 세트 1

3RD-15 · 스토리 모드, 3RD-15 · 하드 모드, 36회차 EX-6 · 전투 2 · 무의식 영역

### 패시브

**자원 회수**: 기계가 파괴될 시 자신의 열정 +5, 자신에게 \[재능 발현\] 1스택 부여. \[재능 발현\] 2스택 중첩 시 \[조용한 격앙\]으로 변경.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**기본 방안 · 1단계**: 광역 공격, 적군 2명에게 110%의

현실 피해를 줌. 이번 공격의 치명

타율 30%, 치명타 피해 40% 증가.

**관례 선택 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 이번 공격의 흡혈률

20% 증가.

### 최종 술식

**매뉴얼 이외의 것**: 광역 공격, 모든 적군에게 275%의

현실 피해를 줌. 이번에 주는 피해

×40%의 HP 회복.

## 스킬 세트 2

31회차 EX-6 · 전투 1 · 무의식 영역, 32회차 EX-6 · 전투 1 · 무의식 영역

### 패시브

**자원 회수**: 기계가 파괴될 시 자신의 열정 +5, 자신에게 \[재능 발현\] 1스택 부여. \[재능 발현\] 2스택 중첩 시 \[조용한 격앙\]으로 변경.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**기본 방안 · 1단계**: 광역 공격, 적군 2명에게 110%의

현실 피해를 줌. 이번 공격의 치명

타율 30%, 치명타 피해 40% 증가.

**관례 선택 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 이번 공격의 흡혈률

20% 증가.

### 최종 술식

**매뉴얼 이외의 것**: 광역 공격, 모든 적군에게 275%의

현실 피해를 줌. 이번에 주는 피해

×40%의 HP 회복.

## 스킬 세트 3

35회차 EX-6 · 전투 2 · 무의식 영역, 58회차 EX-5 · 전투 2 · 무의식 영역

### 패시브

**자원 회수**: 기계가 파괴될 시 자신의 열정 +5, 자신에게 \[재능 발현\] 1스택 부여. \[재능 발현\] 2스택 중첩 시 \[조용한 격앙\]으로 변경.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**기본 방안 · 1단계**: 광역 공격, 적군 2명에게 110%의

현실 피해를 줌. 이번 공격의 치명

타율 30%, 치명타 피해 40% 증가.

**관례 선택 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 이번 공격의 흡혈률

20% 증가.

### 최종 술식

**매뉴얼 이외의 것**: 광역 공격, 모든 적군에게 275%의

현실 피해를 줌. 이번에 주는 피해

×40%의 HP 회복.

## 상태

- **재능 발현**: 공격이 주 목표에게 \[마비\] 부여. 2스택 중첩 시 \[조용한 격앙\]으로 변경(해제 불가)
- **조용한 격앙**: 공격이 주 목표에게 \[마비\] 부여. 피해 보너스 30% 증가, 최종 술식 사용 불가(해제 불가)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Lilya the Militant | 振奋激昂·红弩箭 | 振奮激昂·紅弩箭 | 戦意高揚・リーリャ | 의기양양·릴리아 |
