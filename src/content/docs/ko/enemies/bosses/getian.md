---
title: "갈천 (보스)"
description: "갈천 (보스)는 메아리의 섬에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Getian (Boss)"
  - "葛天（首領）"
  - "葛天（首领）"
  - "葛天（ボス）"
  - "Getian"
  - "葛天"
  - "갈천"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerConfig.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerEpisodeMo.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 산귀 SP-1 | 메아리의 섬 | 통찰III 45레벨 | 285,600 |

## 소개

> 행적을 알 수 없는 우인.
>
> 그는 뼈를 읽고, 새들과 함께 오래된 나무에 있었다. 그것 뿐이다.

## 스킬

### 패시브

**관상법**: 턴 시작 시 랜덤 적군 1명에게 \[알아채기\] 상태 부여

**전체 장악**: 2/3단계가 아닌 주문 공격을 받은 후 자신 열정 +1, 공격자 \[알아채기\] 획득

**만물 내려다보기**: 행동 +2, 2/3단계가 아닌 주문 공격을 받을 시 피해 감면 +30%

**즉각 반격**: 2/3단계가 아닌 주문 공격을 받을 시 자신의 열정이 5일 경우 최종 술식 바로 시전

**섬광 타격**: 추가 행동이 주는 피해 30% 증가

### 주문

**뼈의 유지 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. \[알아채기\] 상태의 목표가 1명 이상일 경우 추가로 현실 피해 30%를 줌

**뼈의 유지 · 2단계**: 광역 공격, 적군 2명에게 140%의 현실 피해를 줌. \[알아채기\] 상태의 목표가 1명 이상일 경우 추가로 현실 피해 30%를 줌

**과거의 피리 소리 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. \[알아채기\] 상태의 목표가 1명 이상일 경우 추가로 1단계 주문-뼈의 유지를 사용해 1회 추격

**과거의 피리 소리 · 2단계**: 광역 공격, 적군 2명에게 140%의 현실 피해를 줌. \[알아채기\] 상태의 목표가 1명 이상일 경우 추가로 1단계 주문-뼈의 유지를 사용해 1회 추격

### 최종 술식

**가지 위의 질문**: 광역 공격, 모든 적군에게 350%의 현실 피해를 줌. 명중 시 목표에게 \[알아채기\] 부여

## 상태

- **알아채기**: 5스택 중첩 후 \[거울 앞\] 해제, \[진실 앞\] 획득
- **거울 앞**: 받는 모든 피해가 1이 됨
- **진실 앞**: 피해 보너스, 피해 감면 25% 증가

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Getian | 葛天 | 葛天 | 葛天 | 갈천 |
