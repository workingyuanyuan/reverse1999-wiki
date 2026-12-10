---
title: "장외 구급대원"
description: "장외 구급대원은 무의식 영역에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Sports Physician"
  - "場邊急救員"
  - "场边急救员"
  - "会場の救急隊員"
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
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 56회차 EX-7 · 전투 1 | 무의식 영역 | 통찰III 45레벨 | 381,194 |

## 소개

> 운동선수의 응급처치를 책임지는 의사.
>
> 프로젝트 규칙이 계속 장황해지자 응급 처치가 필요한 환자 수는 이 에너지가 넘치는 의사의 수요를 만족시키기 어려워졌다.

## 스킬

### 패시브

**응급처치**: 적군 행동 후, 아군 캐릭터 HP가 40%보다 낮을 경우, 장외 구급대원 \[연금 용기\] 주문 1회 시전, 턴마다 최대 1회 적용

**숲의 방울**: 자신의 HP 비율이 50%보다 낮을 경우, 치료율 100% 증가, 치료 후 목표는 \[주문 강화Ⅰ\] 상태 진입, 2턴간 지속

**멈추지 않는 열정**: 자신이 최종 술식에 필요한 열정 -2 획득

### 주문

**본래 습관 · 1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**본래 습관 · 2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**연금 용기 · 1단계**: 광역 치료, 모든 아군이 사용자

공격×80%의 HP 회복.

\[견고\] 1스택 추가 부여.

**연금 용기 · 2단계**: 광역 치료, 모든 아군이 사용자

공격×120%의 HP 회복.

\[견고\] 1스택 추가 부여.

### 최종 술식

**26개의 2차 반응**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 목표에게 1턴간 \[기절\] 부여. 공격 후 자신의 열정 +1

## 상태

- **주문 강화Ⅰ**: 턴 시작 시 랜덤 1장의 주문 단계 +1
- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **기절**: 행동 불가

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Sports Physician | 场边急救员 | 場邊急救員 | 会場の救急隊員 | 장외 구급대원 |
