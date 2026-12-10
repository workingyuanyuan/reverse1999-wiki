---
title: "잠자는 숲속의 공주"
description: "잠자는 숲속의 공주는 메아리의 섬에 등장하며 정신 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Sleeping Beauty"
  - "睡美人"
  - "眠り姫"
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
| 영감 | 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 연극의 굴절 10 | 메아리의 섬 | 통찰III 40레벨 | 403,056 |

## 소개

> 악몽이 몸을 휘감고, 운명의 인물이 깨워주기를 기다린다.

## 스킬

### 패시브

**잠자는 숲속의 공주**: 전투 진입 시 \[꿈이 없는 꿈\] 획득. 자신이 \[꿈이 없는 꿈\] 상태일 시 턴 시작 시마다 피해 보너스, 피해 감면 +15%. 다른 아군이 퇴장 시 최대 HP 25%를 잃음. 턴 시작 시 다른 아군이 없으면 \[꿈이 없는 꿈\] 해제

**꿈의 장막**: 턴 종료 시 \[꿈이 없는 꿈\] 상태가 아니고 \[보호막\]이 없으면 잃은 HPx20%의 보호막 획득. \[보호막\]이 사라지면 최대 HP 10%를 잃음

**해가 뜬 밤**: 턴 종료 시 모든 유닛이 \[대낮\] 획득. 턴 시작 시 모든 유닛이 \[흑야\] 획득

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**맴도는 허밍 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 목표에게 \[연소\] 2스택 부여

**맴도는 허밍 · 2단계**: 광역 공격, 적군 2명에게 150%의 현실 피해를 줌. 명중 시 목표에게 \[연소\] 2스택 부여

**염원의 자유 · 1단계**: 광역 약화, 모든 적군의 치명타 방어 -15%, 현실 방어 -15%, 2턴간 지속

**염원의 자유 · 2단계**: 광역 약화, 모든 적군의 치명타 방어 -20%, 현실 방어 -20%, 2턴간 지속

### 최종 술식

**피가 목까지 차오를 때**: 목표에게 연소 10스택 부여, 목표 이외의 다른 적군에게 연소 5스택 부여, 모든 아군에게 \[격앙\] 1스택 부여, \[간주곡\] 1회 추가 사용, 이번 공격의 마법 위력이 5%\*주 목표가 초과한 연소 스택만큼 증가

## 상태

- **꿈이 없는 꿈**: 행동 불가, 받는 피해 1로 고정(해제 불가)
- **보호막**: 지속시간 동안 피해 1회 방어.
- **대낮**: 공격 -15%, 피해 감면 -15%
- **흑야**: 공격 +15%, 피해 감면 +15%
- **연소**: 받는 치료 효과 15% 감소(효과 중첩 불가). 턴 종료 시 보유자의 공격×4%에 해당하는 고정 피해를 줌(효과 중첩 가능, 최대 30스택 중첩. 모든 연소는 \[상태 이상\] 1개로 간주. 적용 후 스택 절반 차감).
- **격앙**: 공격 시 피해 보너스 +50%(적용 후 1스택 감소)
- **간주곡**: 모든 적군에게 50%의 현실 피해를 줌, 목표가 \[연소\] 상태일 경우 \[연소\] 스택당 10%의 추가 현실 피해를 줌

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Sleeping Beauty | 睡美人 | 睡美人 | 眠り姫 | 잠자는 숲속의 공주 |
