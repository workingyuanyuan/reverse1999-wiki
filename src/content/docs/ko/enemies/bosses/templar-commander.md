---
title: "템플 기사단·단장"
description: "템플 기사단·단장은 각성 영역에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Templar Commander"
  - "聖殿騎士·長官"
  - "圣殿骑士·长官"
  - "テンプル騎士・隊長"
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
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 7회차 EX-4 · 전투 1 | 각성 영역 | 통찰III 45레벨 | 369,170 |

## 소개

> 템플 기사단의 단장. 그의 명령에 따라 곧바로 처리해야 한다.

## 스킬

### 패시브

**여러 나라 중에서**: \[목격\]이 최대치에 도달하면, 템플 기사단·병사 1명을 소환합니다. (필드에 최대 2명의 다른 아군이 존재할 수 있습니다)

**맹세**: 턴 시작 시 다른 아군이 존재할 경우, 자신의 받는 피해 20% 감소, 1턴간 지속

자신이 퇴장 시 다른 아군의 받는 피해 50% 증가, 2턴간 지속

**목격**: \[암살\] 공격을 받을 시 받는 최종 피해 50% 증가

턴마다 목격 증가

목격이 없거나 목격이 낮을 시 모든 공격에 \[암살\] 발동 가능.

목격이 중간 혹은 높을 시 받는 피해 30% 감소.

목격이 높을 시 최대 HP×30%의 \[보호막\] 획득, \[보호막\]이 파괴된 후 목격 초기화

### 주문

**단장의 지시 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 모든 아군의 주는 피해 20% 증가, 2턴간 지속

**단장의 지시 · 2단계**: 단일 공격, 300%의 현실 피해를 줌, 모든 아군의 주는 피해 20% 증가, 2턴간 지속

**단장의 목표 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 모든 아군의 받는 피해 20% 감소, 2턴간 지속

**단장의 목표 · 2단계**: 단일 공격, 300%의 현실 피해를 줌, 모든 아군의 받는 피해 20% 감소, 2턴간 지속

### 최종 술식

**조종자의 진압**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌, 다른 아군이 추격 공격을 하도록 유도

## 상태

- **목격**: \[암살\] 공격을 받을 시 받는 피해 50% 증가

  목격이 없거나 목격이 낮을 시 모든 공격에 \[암살\] 발동 가능

  목격이 중간 혹은 높을 시 받는 피해 30% 감소

  목격이 높을 시 최대 HP×30%의 \[보호막\] 획득, \[보호막\]이 파괴된 후 목격 초기화
- **암살**: 공격 목표와의 치명타 기술 차이 100당 이번 공격으로 주는 최종 피해 추가로 5% 증가
- **보호막**: 지속시간 동안 피해 1회 방어.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Templar Commander | 圣殿骑士·长官 | 聖殿騎士·長官 | テンプル騎士・隊長 | 템플 기사단·단장 |
