---
title: "곡랑 (보스)"
description: "곡랑 (보스)는 메아리의 섬에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Jiu Niangzi (Boss)"
  - "曲娘（首領）"
  - "曲娘（首领）"
  - "曲娘（ボス）"
  - "Jiu Niangzi"
  - "曲娘"
  - "곡랑"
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
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 천체의 흉조 SP-1 | 메아리의 섬 | 통찰III 45레벨 | 336,000 |

## 스킬

### 패시브

**생각 품기**: 전투 진입 시, \[술\] 3스택 획득. 턴 종료 시 모든 아군이 보유한 \[속성 증가\] \[버프 상태\] \[카운터\] \[보호막\] \[음송\] 상황에 따라 \[술\] 획득 (위 상태를 4종 보유할 때마다 \[술\] 1스택 획득, 최대 3스택 획득 가능, 4의 배수만 인정되며 초과된 부분은 버림).

**흥을 다하여**: 공격 또는 치료받은 후 자신이 \[술\] 1스택 획득. 턴 시작 시 자신이 \[술\] 10스택 이상 보유했을 경우 자신이 1턴간 \[숙취\] 상태 진입

**눈 녹는 춤사위**: 턴 시작 시 \[원액\] 보유 시 \[원액\] 3스택 획득, 아닐 경우 \[원액\] 5스택 획득

**샤먼의 리듬**: 공격받은 후 \[원액\] 1스택 차감, 턴 종료 시 \[원액\]을 보유한 경우 최종 술식 시전

**손 끝의 타격**: 추가 행동이 주는 피해 30% 증가

**동작의 조화**: 행동+1, 최종 술식 시전 후 열정 +2

### 주문

**한잔 더 · 1단계**: 단일 공격 160%의 현실 피해를 줌. 자신이 \[술\] 상태일 경우 랜덤 수량의 \[술\] 1-3스택을 소모하여 목표에게 현실 피해의 추격 1회 시전. \[술\]을 1스택 소모할 때마다 현실 피해 60% 증가(\[술\]의 1/2/3스택 소모 확률은 각 20%/40%/40%).

**한잔 더 · 2단계**: 단일 공격, 240%의 현실 피해를 줌. 자신이 \[술\] 상태일 경우 랜덤 수량의 \[술\] 1-3스택을 소모하여 목표에게 현실 피해의 추격 1회 시전. \[술\]을 1스택 소모할 때마다 현실 피해 60% 증가(\[술\]의 1/2/3스택 소모 확률은 각 20%/40%/40%).

**백주 국자 · 1단계**: 자신 음송, \[술\] 3스택과 \[흥을 다하여\] 1스택 획득, 1턴간 \[취기\] 진입.

**백주 국자 · 2단계**: 자신 음송, \[술\] 6스택과 \[흥을 다하여\] 1스택 획득, 1턴간 \[취기\] 진입.

### 최종 술식

**백주와 아수라장**: 광역 공격, 350%의 현실 피해를 줌. 적의 수가 3 이하일 경우, 1명이 줄어들 때마다 100%의 현실 피해를 추가로 입힘, 해당 효과는 최대 200%의 현실 피해까지 증가. 시전 전 자신의 \[술\]이 6스택 이상일 경우, \[술\] 6스택을 소모하여 이번 공격의 방어 무시율 100% 증가. 시전 전 자신의 \[술\]이 6스택 미만일 경우, \[술\] 6스택과 \[흥을 다하여\] 2스택 획득.

## 상태

- **술**: 곡랑의 다음 피해 주문이 강화 획득(효과 중첩 가능, 해제 불가).
- **카운터**: 지속적인 카운터 상태 부여, 공격받을 시 효과 발동.
- **보호막**: 지속시간 동안 피해 1회 방어.
- **숙취**: 행동 후 추가로 랜덤 적군에게 1단계 주문-한잔더를 시전해 추격
- **원액**: 피해 감면 +5%, 피해 보너스 +5%, 해제 불가, 중첩 가능
- **흥을 다하여**: \[한잔 더\] 시전 시 소모하는 \[술\]의 최대 수량 1스택 증가, 최소 수량 1스택 증가, 부족할 경우 모든 \[술\] 소모(적용 후 1스택 감소).
- **취기**: 턴 시작 시 여전히 해당 음송 상태일 경우, HP 비율이 가장 낮은 적군 1명에게 \[한잔 더\] 1단계 시전(음송 시 행동 불가, 최종 술식 공격받은 후 해제).

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Jiu Niangzi | 曲娘 | 曲娘 | 曲娘 | 곡랑 |
