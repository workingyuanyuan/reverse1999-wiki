---
title: "사악한 전도사"
description: "사악한 전도사는 4TH에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "사악한 전도사의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Phantom Etiquette"
  - "濁導從者"
  - "浊导从者"
  - "ファントムエチケット"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 등장 챕터 | [4TH 호랑이들의 황금](/ko/enemies/4th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 4TH-13 | 스토리 모드 | 통찰II 5레벨 | 11,931 | 1 |
| 4TH-13 | 하드 모드 | 통찰II 35레벨 | 16,885 | 2 |

## 소개

> 재건 신도의 환영,
>
> 안내하는 자의 분신 혹은 그의 조각이다.
>
> 그녀의 가장 충직한 분신이자
>
> 그녀만을 위해 세상에 존재한다.

## 스킬 세트 1

4TH-13 · 스토리 모드

### 패시브

**과거 추적**: 공격받을 시 자신의 HP가 50%보다

낮을 경우, 적군의 모든 열정 흡수

(최대 1회 발동)

**술식의 여파Ⅰ**: 최종 술식 시전 후 자신에게

\[격앙\] 1스택 부여.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**사라져라 · 1단계**: 광역 공격, 적군 2명에게 135%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 낮을 경우, 40%의 추가

정신 피해를 줌.

**환상 만발 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

### 최종 술식

**비합리적 조화물**: 광역 공격, 모든 적군에게 275%의

정신 피해를 줌. 이번에 주는 피해

×40%의 HP 회복.

## 스킬 세트 2

4TH-13 · 하드 모드

### 패시브

**과거 추적**: 공격받을 시 자신의 HP가 50%보다

낮을 경우, 적군의 모든 열정 흡수

(최대 1회 발동)

**술식의 여파Ⅰ**: 최종 술식 시전 후 자신에게

\[격앙\] 1스택 부여.

**연속 행동Ⅱ**: 행동 횟수 +2

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**사라져라 · 1단계**: 광역 공격, 적군 2명에게 135%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 낮을 경우, 40%의 추가

정신 피해를 줌.

**환상 만발 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

### 최종 술식

**비합리적 조화물**: 광역 공격, 모든 적군에게 275%의

정신 피해를 줌. 이번에 주는 피해

×40%의 HP 회복.

## 상태

- **격앙**: 공격 시 피해 보너스 +50%(적용 후 1스택 감소)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Phantom Etiquette | 浊导从者 | 濁導從者 | ファントムエチケット | 사악한 전도사 |
