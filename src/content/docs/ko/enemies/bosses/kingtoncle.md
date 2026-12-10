---
title: "종이상자의 왕"
description: "종이상자의 왕은 먼지 소탕에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Kingtoncle"
  - "紙箱之主"
  - "纸箱之主"
  - "ロード・紙箱カーバンクル"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 등장 챕터 | [먼지 소탕](/ko/enemies/resource-stages/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| LP-05 | 먼지 소탕 | 통찰I 40레벨 | 7,724 |
| LP-06 | 먼지 소탕 | 통찰II 10레벨 | 9,370 |

## 소개

> 미세입자를 삼킨 크리터의 왕,
>
> 몸짓이 너무 큰 나머지 이제는
>
> 종이 상자에 들어갈 수 없다.
>
> 하지만 여전히 무언가에 감싸지는
>
> 느낌을 좋아한다.

## 스킬

### 패시브

**예민한 후각**: HP가 30%보다 낮은 적군 공격 시 주는 피해 15% 증가.

### 주문

**즐거운 마음 · 1단계**: 단일 공격, 150%의 정신 피해를 줌.

HP가 가장 낮은 단일 아군이 사용자

공격×40%의 HP를 회복.

**즐거운 마음 · 2단계**: 단일 공격, 225%의 정신 피해를 줌.

HP가 가장 낮은 단일 아군이 사용자

공격×60%의 HP를 회복.

**금빛 분위기 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**금빛 분위기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**모든 것과 표현법**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 공격 후 대상에게 \[쇠약\] 1스택 부여

## 상태

- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Kingtoncle | 纸箱之主 | 紙箱之主 | ロード・紙箱カーバンクル | 종이상자의 왕 |
