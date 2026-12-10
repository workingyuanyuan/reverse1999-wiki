---
title: "시바상"
description: "시바상은 무의식 영역에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Shiva Statue"
  - "濕婆像"
  - "湿婆像"
  - "シヴァ像"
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
| 25회차 EX-5 · 전투 2 | 무의식 영역 | 통찰III 10레벨 | 76,116 |
| 26회차 EX-5 · 전투 2 | 무의식 영역 | 통찰III 10레벨 | 76,116 |

## 소개

> 허망과 진실의 경계를 넘어선 조작된 신상,
>
> 세계의 불멸은 윤회 속에 있고, 파멸은 윤회의 일환이다.

## 스킬

### 패시브

**철저한 와해Ⅲ**: 전투 진입 시 최대 HP×30%의 \[주법의 가호\] 획득(최대 1회 발동). \[주법의 가호\]를 잃으면 2턴간 \[취약\] 상태 진입.

**석상의 화신**: 전투 진입 후 3턴 시작 시마다 자신의 최대 HP×20%의 \[석상의 화신\] 획득. 턴 시작 시 \[보호막\]을 보유한 경우 자신이 1턴간 도발 획득. 다른 아군에게 1턴간 \[호신 결계\] 부여.

**드높은 기세**: 전투 진입 시 열정 +3

### 주문

**고행 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**항마 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 대상이 받는 피해 10% 증가, 1턴간 지속

### 최종 술식

**우주는 이곳에서 끝을 맺고**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. 자신의 흡혈률 30% 증가. 보호막을 잃으면 해당 효과 소멸. \[보호막\] 상태가 아니면 자신 최대 HP×30%의 \[주법의 가호\] 획득. 3턴간 지속.

## 상태

- **주법의 가호**: 보호막: 치명타 방어 +20%, 피해 보너스 +20%. 취약 상태에 빠지지 않음.
- **취약**: 피해 감면 -30%, 치명타 방어 -30%
- **석상의 화신**: 피해 감면 +20%, 다른 아군 보호.
- **보호막**: 지속시간 동안 피해 1회 방어.
- **호신 결계**: 피해 감면 50% 증가, 턴 종료 시 열정 1 획득.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Shiva Statue | 湿婆像 | 濕婆像 | シヴァ像 | 시바상 |
