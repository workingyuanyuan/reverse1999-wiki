---
title: "매그너스 괴수"
description: "매그너스 괴수는 10TH 및 무의식 영역에 등장하며 현실 피해를 주는 지능 및 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "매그너스 괴수의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Magnus"
  - "馬格努斯巨獸"
  - "马格努斯巨兽"
  - "巨獣マグヌス"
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
  - title: "Reverse: 1999 Wiki (Fandom), Magnus (Enemy), 판 108053"
    url: https://reverse1999.fandom.com/wiki/Magnus_(Enemy)?oldid=108053
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 지능, 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [10TH 복낙원](/ko/enemies/10th/), [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 10TH-04 | 스토리 모드 | 지능 | 통찰III 1레벨 | 26,699 | 1 |
| 10TH-04 | 하드 모드 | 지능 | 통찰III 30레벨 | 31,176 | 2 |
| 55회차 EX-6 · 전투 2 | 무의식 영역 | 천체 | 통찰III 20레벨 | 201,085 | 3 |

## 소개

> 고르곤 바다 괴물의 먼 친척, 선장들이 기피하며 언급조차 꺼리는 존재이다. 녀석은 당신의 몸, 기억, 의지, 모든 것을 삼킬 수 있다. 그리고 바다는 다시 고요해진다.

## 스킬 세트 1

10TH-04 · 스토리 모드

### 패시브

**해류의 비호**: 받는 피해 40% 감소. 받는 고정 피해 100% 증가.

**기진맥진**: 최종 술식 시전 시 열정 3포인트만 필요, 최종 술식을 2회 시전 할때마다 \[탈진\] 획득

**심연 속 주시**: 턴 종료 시 필드에 \[변이 오리티우\]가 2기 미만일 경우 \[변이 오리티우\] 1기 소환. 다른 아군이 피해를 줄 시 자신이 피해량 20%의 HP 회복

**군집 행위**: 전투 진입 시 자신에게 \[내한성\] 12스택 부여

### 주문

**지각 진동 · 1단계**: 단일 강화, 랜덤 아군에게 \[격앙\] 1스택 부여. 자신이 \[탈진\] 상태일 경우 효과가 최대 HP 5% 회복 및 랜덤 아군 1명을 삼키고 최대 HP 5% 추가 회복으로 교체

**지각 진동 · 2단계**: 단일 강화, 랜덤 아군에게 \[격앙\] 2스택 부여. 자신이 \[탈진\] 상태일 경우 효과가 최대 HP 8% 회복 및 랜덤 아군 1명을 삼키고 최대 HP 5% 추가 회복으로 교체

### 최종 술식

**알 수 없는 자의 시선**: 광역 강화, 다른 아군에게 자신 공격\*100%의 \[보호막\] 부여. 적군의 임의 유닛이 \[추위\] 또는 \[빙결\] 상태일 경우 \[보호막\]이 공격\*200%로 증가

## 스킬 세트 2

10TH-04 · 하드 모드

### 패시브

**해류의 비호**: 받는 피해 40% 감소. 받는 고정 피해 100% 증가.

**기진맥진**: 최종 술식 시전 시 열정 3포인트만 필요, 최종 술식을 2회 시전 할때마다 \[탈진\] 획득

**심연 속 주시**: 턴 종료 시 필드에 \[변이 오리티우\]가 2기 미만일 경우 \[변이 오리티우\] 1기 소환. 다른 아군이 피해를 줄 시 자신이 피해량 20%의 HP 회복

**군집 행위**: 전투 진입 시 자신에게 \[내한성\] 12스택 부여

### 주문

**지각 진동 · 1단계**: 단일 강화, 랜덤 아군에게 \[격앙\] 1스택 부여. 자신이 \[탈진\] 상태일 경우 효과가 최대 HP 5% 회복 및 랜덤 아군 1명을 삼키고 최대 HP 5% 추가 회복으로 교체

**지각 진동 · 2단계**: 단일 강화, 랜덤 아군에게 \[격앙\] 2스택 부여. 자신이 \[탈진\] 상태일 경우 효과가 최대 HP 8% 회복 및 랜덤 아군 1명을 삼키고 최대 HP 5% 추가 회복으로 교체

### 최종 술식

**알 수 없는 자의 시선**: 광역 강화, 다른 아군에게 자신 공격\*100%의 \[보호막\] 부여. 적군의 임의 유닛이 \[추위\] 또는 \[빙결\] 상태일 경우 \[보호막\]이 공격\*200%로 증가

## 스킬 세트 3

55회차 EX-6 · 전투 2 · 무의식 영역

### 패시브

**해류의 비호**: 받는 피해 40% 감소. 받는 고정 피해 100% 증가.

**기진맥진**: 최종 술식 시전 시 열정 3포인트만 필요, 최종 술식을 2회 시전 할때마다 \[탈진\] 획득

**재단의 지원**: 적군이 최종 술식 시전 후 재단의 지원 포격 발동, 매그너스 괴수에게 최대 HP 5%의 고정 피해를 줌

### 주문

**지각 진동 · 1단계**: 단일 강화, 랜덤 아군에게 \[격앙\] 1스택 부여. 자신이 \[탈진\] 상태일 경우 효과가 최대 HP 5% 회복 및 랜덤 아군 1명을 삼키고 최대 HP 5% 추가 회복으로 교체

**지각 진동 · 2단계**: 단일 강화, 랜덤 아군에게 \[격앙\] 2스택 부여. 자신이 \[탈진\] 상태일 경우 효과가 최대 HP 8% 회복 및 랜덤 아군 1명을 삼키고 최대 HP 5% 추가 회복으로 교체

### 최종 술식

**알 수 없는 자의 시선**: 광역 강화, 다른 아군에게 자신 공격\*100%의 \[보호막\] 부여. 적군의 임의 유닛이 \[추위\] 또는 \[빙결\] 상태일 경우 \[보호막\]이 공격\*200%로 증가

## 상태

- **탈진**: 피해 감면 -20%
- **변이 오리티우**: 선천적으로 온화하지만

  공격성을 숨기고 있는 비행 크리터,

  삶의 터전을 떠날 수 없는 이들에게

  재건의 유혹은 아주 매력적이었다.

  그들은 새로운 보금자리를 얻게 될 것이다.
- **내한성**: 극지 원주민은 이미 극지의 추운 환경에 적응함, \[깊은 한기\] 방어 가능, 현실 피해를 받은 후 1스택 감소
- **격앙**: 공격 시 피해 보너스 +50%(적용 후 1스택 감소)
- **보호막**: 지속시간 동안 피해 1회 방어.
- **추위**: 2스택 중첩 시 빙결로 변경 또는 이미 존재하는 빙결 1턴 연장.
- **빙결**: 행동 불가, 정신 피해 공격을 받은 후 해제.
- **깊은 한기**: 추운 환경의 영향을 받아 턴 종료 시 최대 HP 3%의 고정 피해를 줌, 주문 또는 최종 술식 사용 후 1스택 차감(최대 8스택 중첩, 최소 1스택 보류, 해제 불가)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Magnus | 马格努斯巨兽 | 馬格努斯巨獸 | 巨獣マグヌス | 매그너스 괴수 |
