---
title: "로봇Ⅰ형"
description: "로봇Ⅰ형은 각성 영역에 등장하며 현실 피해를 주는 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Robot Type I"
  - "機器人Ⅰ型"
  - "机器人Ⅰ型"
  - "ロボットⅠ型"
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
| 8회차 EX-3 · 전투 1 | 각성 영역 | 통찰III 20레벨 | 250,451 |

## 소개

> '신인류' 보안 업체의 경비형 로봇. 가격이 저렴해 많은 사람에게 인기를 끌고 있다.
>
> 획기적인 최초 모델로 다른 모델에 비해 많은 기념비적인 의미를 지니고 있다.

## 스킬

### 패시브

**기체 보강Ⅰ**: 받는 현실 피해 10% 감소

### 주문

**위반 경고 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**위반 경고 · 2단계**: 단일 공격, 300%의 현실 피해를 줌.

**위협 저지 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

**위협 저지 · 2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

### 최종 술식

**제압형 시스템α**: 광역 공격, 모든 적군의 \[속성 증가\]

\[버프 상태\] \[카운터\] 해제 후

300%의 현실 피해를 줌.

## 상태

- **카운터**: 지속적인 카운터 상태 부여, 공격받을 시 효과 발동.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Robot Type I | 机器人Ⅰ型 | 機器人Ⅰ型 | ロボットⅠ型 | 로봇Ⅰ형 |
