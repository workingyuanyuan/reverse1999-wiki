---
title: "퍼그"
description: "퍼그는 무의식 영역에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Pug Dog"
  - "癩皮狗"
  - "癞皮狗"
  - "野良犬"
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
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 61회차 EX-5 · 전투 2 | 무의식 영역 | 통찰III 10레벨 | 68,983 |

## 소개

> 베테랑 암시장 브로커.
>
> 구매자를 위해 가장 적절한 마도학 제품을 수소문해 주고, 마도학 제품에게는 가장 후한 구매자를 찾아준다.

## 스킬

### 패시브

**궁지에 몰린 쥐**: 행동 후 자신에게 \[총력\] 1스택 부여, 최종 술식으로 \[총력\] 1스택 추가 획득

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**피의 장부 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. 명중 시 대상에게 1턴간 \[출혈\] 상태 부여

**피의 장부 · 2단계**: 단일 공격, 300%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[출혈\] 상태 부여

**살벌한 생존 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. 공격 시 목표가 \[출혈\] 상태인 경우 주는 피해 40% 증가

**살벌한 생존 · 2단계**: 단일 공격, 300%의 현실 피해를 줌. 공격 시 목표가 \[출혈\] 상태인 경우 주는 피해 40% 증가

### 최종 술식

**장물 처리는 과감히!**: 광역 공격, 400%의 현실 피해를 줌. 공격 시 목표가 \[출혈\] 상태인 경우 살벌한 생존 1회 시전

## 상태

- **총력**: 주는 피해 5% 증가(중첩 가능, 최대 50스택 중첩, 해제 불가).
- **출혈**: 행동 후 사용자 공격×100%의 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Pug Dog | 癞皮狗 | 癩皮狗 | 野良犬 | 퍼그 |

## 서비스별 차이

- 글로벌 클라이언트에서 61회차 EX-5 · 전투 2의 퍼그 영감은 야수이다.
