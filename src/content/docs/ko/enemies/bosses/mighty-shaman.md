---
title: "공무의 샤먼"
description: "공무의 샤먼은 무의식 영역에 등장하며 현실 피해를 주는 암석 및 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "공무의 샤먼의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Mighty Shaman"
  - "孔武的薩滿"
  - "孔武的萨满"
  - "たくましいシャーマン"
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
| 영감 | 암석, 야수 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 38회차 EX-6 · 전투 2 | 무의식 영역 | 암석 | 통찰III 20레벨 | 163,549 | 1 |
| 47회차 EX-6 · 전투 2 | 무의식 영역 | 암석 | 통찰III 20레벨 | 147,462 | 1 |
| 57회차 EX-6 · 전투 2 | 무의식 영역 | 야수 | 통찰III 20레벨 | 147,462 | 2 |
| 59회차 EX-7 · 전투 2 | 무의식 영역 | 암석 | 통찰III 45레벨 | 287,462 | 1 |
| 61회차 EX-6 · 전투 2 | 무의식 영역 | 암석 | 통찰III 20레벨 | 147,462 | 1 |

## 소개

> 기나긴 수행 속에서 그는 날카로운 칼날을 감추고 점차 자연과 생명의 본질을 깨닫게 되었다.

## 스킬 세트 1

38회차 EX-6 · 전투 2 · 무의식 영역, 47회차 EX-6 · 전투 2 · 무의식 영역, 59회차 EX-7 · 전투 2 · 무의식 영역, 61회차 EX-6 · 전투 2 · 무의식 영역

### 패시브

**통달한 고대 철학**: 전투 진입 시 \[자연의 비호\] 2스택 획득. 2턴 시작 시마다 \[자연의 비호\] 1스택 획득.

**급소 타격**: 공격 목표의 HP가 60%보다 낮을 시 2턴간 \[열상Ⅰ\] 상태 진입. \[상태 이상\] 중인 목표 공격 시 치명타율 100% 증가.

**심장 체술**: 턴 종료 시 자신에게 \[총력\] 1스택 부여(중첩 가능).

**석상의 보호**: 턴 종료 시 자신이 \[호신 결계\] 중일 때 자신의 열정 +1. 공격받을 시 자신이 \[호신 결계\] 중일 때 이번 피해 감면 50% 증가. \[호신 결계\] 상태가 아니면 \[마비\] 1스택 획득.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**견습 무용술 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**견습 무용술 · 2단계**: 단일 공격, 250%의 현실 피해를 줌. 자신에게 \[자연의 비호\] 1스택 부여.

**영혼의 매개체 · 1단계**: 광역 약화, 모든 적군의 받는 피해 10% 증가. 현실 방어, 정신 방어 15% 감소. 2턴간 지속.

**영혼의 매개체 · 2단계**: 광역 약화, 모든 적군의 받는 피해 20% 증가. 현실 방어, 정신 방어 15% 감소. 2턴간 지속.

### 최종 술식

**인류의 의지**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 주 목표에게 주는 치명타율 증가 효과가 20% 증가, 초과한 치명타율은 치명타 피해로 전환. 추가로 250%의 현실 피해를 줌.

## 스킬 세트 2

57회차 EX-6 · 전투 2 · 무의식 영역

### 패시브

**통달한 고대 철학**: 전투 진입 시 \[자연의 비호\] 2스택 획득. 2턴 시작 시마다 \[자연의 비호\] 1스택 획득.

**급소 타격**: 공격 목표의 HP가 60%보다 낮을 시 2턴간 \[열상Ⅰ\] 상태 진입. \[상태 이상\] 중인 목표 공격 시 치명타율 100% 증가.

**심장 체술**: 턴 종료 시 자신에게 \[총력\] 1스택 부여(중첩 가능).

**석상의 보호**: 턴 종료 시 자신이 \[호신 결계\] 중일 때 자신의 열정 +1. 공격받을 시 자신이 \[호신 결계\] 중일 때 이번 피해 감면 50% 증가. \[호신 결계\] 상태가 아니면 \[마비\] 1스택 획득.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**견습 무용술 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**견습 무용술 · 2단계**: 단일 공격, 250%의 현실 피해를 줌. 자신에게 \[자연의 비호\] 1스택 부여.

**영혼의 매개체 · 1단계**: 광역 약화, 모든 적군의 받는 피해 10% 증가. 현실 방어, 정신 방어 15% 감소. 2턴간 지속.

**영혼의 매개체 · 2단계**: 광역 약화, 모든 적군의 받는 피해 20% 증가. 현실 방어, 정신 방어 15% 감소. 2턴간 지속.

### 최종 술식

**인류의 의지**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 주 목표에게 주는 치명타율 증가 효과가 20% 증가, 초과한 치명타율은 치명타 피해로 전환. 추가로 250%의 현실 피해를 줌.

## 상태

- **자연의 비호**: 최종 술식 사용 후 해당 상태 5스택 소모(부족한 경우 전부 소모), 같은 수량의 열정 회복.
- **열상Ⅰ**: 공격받을 시 추가로 사용자 공격×20%의 고정 피해를 받음
- **총력**: 주는 피해 5% 증가(중첩 가능, 최대 50스택 중첩, 해제 불가).
- **호신 결계**: 피해 감면 50% 증가, 턴 종료 시 열정 1 획득.
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Mighty Shaman | 孔武的萨满 | 孔武的薩滿 | たくましいシャーマン | 공무의 샤먼 |
