---
title: "형제단 거물"
description: "형제단 거물은 8TH에 등장하며 현실 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Brotherhood Big Shot"
  - "兄弟會大咖"
  - "兄弟会大腕"
  - "ブラザーズの大物"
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
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [8TH 슬픈 열대](/ko/enemies/8th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 8TH-11 | 스토리 모드 | 통찰II 50레벨 | 19,070 |
| 8TH-11 | 하드 모드 | 통찰III 30레벨 | 21,469 |

## 소개

> 사도 형제단의 싸움꾼. 격투 대회의 스타였던 것으로 보인다.
>
> 퇴역한 격투 선수들은 화려한 기술보다는 견고한 샷건이 더 신뢰할 만하다는 것을 잘 알고 있다.

## 스킬

### 패시브

**생존 기술**: 전투 진입 시 1턴간 \[영리\] 상태 진입

**보급 무효**: 첫 턴 시작 시 적군의 주문 더미에 \[빈 탄피\] 12장 추가

### 주문

**격투술 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[뜨거운 상처\] 1스택 부여, 2턴간 지속

**격투술 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[뜨거운 상처\] 2스택 부여, 2턴간 지속

**진동탄 · 1단계**: 광역 공격, 적군 2명에게 100%의 현실 피해를 줌. 명중 시 목표에게 \[뜨거운 상처\] 1스택 부여, 2턴간 지속

**진동탄 · 2단계**: 광역 공격, 적군 2명에게 100%의 현실 피해를 줌. 명중 시 목표에게 \[뜨거운 상처\] 2스택 부여, 2턴간 지속

### 최종 술식

**피날레**: 단일 공격, 350%의 정신 피해를 줌. 1턴간 \[영리\] 상태 진입

## 상태

- **영리**: 모든 최종 술식이 아닌 공격을 회피.
- **빈 탄피**: 아무런 효과도 없는 주문(사용 후 소멸, 행동 횟수 1 소모)
- **뜨거운 상처**: 받는 치료 효과 -10%. 공격받을 시 추가로 자신 공격x20%의 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Brotherhood Big Shot | 兄弟会大腕 | 兄弟會大咖 | ブラザーズの大物 | 형제단 거물 |
