---
title: "치안 경찰"
description: "치안 경찰은 각성 영역에 등장하며 현실 피해를 주는 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Police Officer"
  - "治安警察"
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
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 12회차 EX-3 · 전투 2 | 각성 영역 | 통찰III 20레벨 | 253,367 |

## 소개

> 런던 경찰청 소속의 이들은 생존과 자신 뒤의 가족을 위해 질서를 지킨다.
>
> 융통성 없고 정의감 강한 그는 진압봉과 권력을 손에 넣은 후 더욱 거침이 없다.

## 스킬

### 패시브

**경계Ⅱ**: 다른 아군 퇴장 시 자신의 열정 +2

**두려움 집행**: \[마비\] \[기절\] 상태인 적 공격 시 주는 피해 30% 증가.

### 주문

**경고 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**경고 · 2단계**: 단일 공격, 200%의 현실 피해를 줌. 명중 시 대상에게 \[마비\] 1스택 부여

**단속 · 1단계**: 단일 공격, 160%의 현실 피해를 줌.

목표의 HP가 50%보다 낮을 경우,

60%의 추가 현실 피해를 줌.

**단속 · 2단계**: 단일 공격, 240%의 현실 피해를 줌.

목표의 HP가 50%보다 낮을 경우,

90%의 추가 현실 피해를 줌.

### 최종 술식

**무력적 위협**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 대상에게 \[마비\] 1스택 부여.

## 상태

- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.
- **기절**: 행동 불가

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Police Officer | 治安警察 | 治安警察 | 治安警察 | 치안 경찰 |
