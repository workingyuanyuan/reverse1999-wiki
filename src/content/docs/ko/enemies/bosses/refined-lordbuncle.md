---
title: "신사 카벙클의 왕"
description: "신사 카벙클의 왕은 메아리의 섬 및 무의식 영역에 등장하며 정신 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "신사 카벙클의 왕의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Refined Lordbuncle"
  - "紳士卡邦克魯之主"
  - "绅士卡邦克鲁之主"
  - "ロード・紳士カーバンクル"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerConfig.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerEpisodeMo.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/), [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 연극의 굴절 5 | 메아리의 섬 | 통찰III 10레벨 | 150,599 | 1 |
| 59회차 EX-5 · 전투 1 | 무의식 영역 | 통찰III 10레벨 | 57,549 | 2 |

## 소개

> 인간의 습성을 흉내 내는 크리터의 왕.
>
> 가장 까탈스러운 신사조차 흠잡을 데가 없는 자신의 매너와 행동에 녀석은 늘 자부심을 느낀다. 이 신사가 맑은 정신만 유지할 수 있다면 더 좋을 텐데.

## 스킬 세트 1

연극의 굴절 5 · 메아리의 섬

### 패시브

**신사 정신**: 공격받은 후 공격자가 \[무례햇\] 1스택 획득. \[무례햇\] 상태인 목표를 공격 시, 자신 공격×50%의 고정 피해를 부여하고 \[무례햇\] 1스택 소모

**예민한 후각**: HP가 30%보다 낮은 적군 공격 시 주는 피해 15% 증가.

**불에 약한 털**: 피해 회복 100% 증가. 턴 종료 시 남은 연소 스택당 자신에게 \[탄내\] 1스택 부여

### 주문

**품위 유지! · 1단계**: 단일 공격, 150%의 정신 피해를 줌.

HP가 가장 낮은 단일 아군이 사용자

공격×40%의 HP를 회복.

**품위 유지! · 2단계**: 단일 공격, 225%의 정신 피해를 줌.

HP가 가장 낮은 단일 아군이 사용자

공격×60%의 HP를 회복.

**이것이 품격! · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**이것이 품격! · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**예절서 357페이지**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 공격 후 대상에게 \[쇠약\] 1스택 부여

## 스킬 세트 2

59회차 EX-5 · 전투 1 · 무의식 영역

### 패시브

**신사 정신**: 공격받은 후 공격자가 \[무례햇\] 1스택 획득. \[무례햇\] 상태인 목표를 공격 시, 자신 공격×50%의 고정 피해를 부여하고 \[무례햇\] 1스택 소모

**예민한 후각**: HP가 30%보다 낮은 적군 공격 시 주는 피해 15% 증가.

### 주문

**품위 유지! · 1단계**: 단일 공격, 150%의 정신 피해를 줌.

HP가 가장 낮은 단일 아군이 사용자

공격×40%의 HP를 회복.

**품위 유지! · 2단계**: 단일 공격, 225%의 정신 피해를 줌.

HP가 가장 낮은 단일 아군이 사용자

공격×60%의 HP를 회복.

**이것이 품격! · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**이것이 품격! · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**예절서 357페이지**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 공격 후 대상에게 \[쇠약\] 1스택 부여

## 상태

- **무례햇**: 신사들에게 공격받은 후 추가로 고정 피해를 받음
- **탄내**: 피해 회복 -1%, 10스택 중첩 후 \["나 불나써"\]로 변경(탄내 1턴간 지속)
- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)
- **"나 불나써"**: 행동 불가. 피해 회복 -100%, 1턴간 지속

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Refined Lordbuncle | 绅士卡邦克鲁之主 | 紳士卡邦克魯之主 | ロード・紳士カーバンクル | 신사 카벙클의 왕 |
