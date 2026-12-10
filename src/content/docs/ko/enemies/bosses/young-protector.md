---
title: "어린 보호자"
description: "어린 보호자는 무의식 영역에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Young Protector"
  - "年幼的保護者"
  - "年幼的保护者"
  - "幼い守護者"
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
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 25회차 EX-4 · 전투 2 | 무의식 영역 | 통찰III 1레벨 | 59,574 |
| 26회차 EX-4 · 전투 2 | 무의식 영역 | 통찰III 1레벨 | 59,574 |

## 소개

> 대대손손 전해져 오는 경험이 그녀에게 망토를 걸치고 도끼를 손에 쥐도록 가르쳐주었다.

## 스킬

### 패시브

**사냥 본능**: 전투 진입 및 3턴마다 \[은 탄환\] 1개 획득.

**사냥 본능Ⅱ**: 전투 진입 시 공격 5% 증가.

### 주문

**은 탄환 발사 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표의 HP가

50%보다 높을 경우, 50%의

추가 현실 피해를 줌.

**은 탄환 발사 · 2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표의 HP가

50%보다 높을 경우, 75%의

추가 현실 피해를 줌.

**크게 휘두르기 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표의 HP가

50%보다 낮을 경우, 50%의

추가 현실 피해를 줌.

**크게 휘두르기 · 2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표의 HP가

50%보다 낮을 경우, 75%의

추가 현실 피해를 줌.

### 최종 술식

**늑대보다 무서운**: 단일 공격, 450%의 현실 피해를 줌.

이번에 주는 피해×50%의 HP 회복.

## 상태

- **은 탄환**: 공격 후 3턴간 주 목표의 현실 방어 -20%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Young Protector | 年幼的保护者 | 年幼的保護者 | 幼い守護者 | 어린 보호자 |
