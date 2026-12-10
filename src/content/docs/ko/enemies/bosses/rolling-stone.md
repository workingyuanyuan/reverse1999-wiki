---
title: "로큰롤 고스트"
description: "로큰롤 고스트는 메아리의 섬에 등장하며 정신 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Rolling Stone"
  - "搖滾孤魂"
  - "摇滚孤魂"
  - "ロックンロールの魂"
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
| 피해 유형 | 정신 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 천체의 흉조 8 | 메아리의 섬 | 통찰III 30레벨 | 305,524 |

## 소개

> 영원한 자유로움과 영원한 역경, 모든 별이 널 지켜보고 있어. 부끄러워하지 말고 함께 로큰롤을 즐기자!

## 스킬

### 패시브

**새로운 것 듣기**: 해당 턴에 주동적으로 주문을 사용하지 않은 경우, 턴 종료 시 \[설레는 마음\] 상태 진입

**로큰롤 포에버**: 최종 술식 시전 후 모든 동행 오디오 회수

**삼중주**: 턴 종료 시 HP가 80%/60%/40%/20%보다 낮을 경우, 순서대로 동행 오디오 3개 소환(각 단계별 최대 1회 발동)

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**귀를 즐겁게 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**귀를 즐겁게 · 2단계**: 단일 공격, 300%의 정신 피해를 줌.

**눈을 밝게 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**눈을 밝게 · 2단계**: 광역 공격, 적군 2명에게 175%의

정신 피해를 줌. 치명타 시 대상의

열정 -1

### 최종 술식

**기쁨과 잠 못 드는 밤**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌.

## 상태

- **설레는 마음**: 치명타율 +50%, 초과한 치명타율은 치명타 피해로 전환. 치명타 후 소멸.
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Rolling Stone | 摇滚孤魂 | 搖滾孤魂 | ロックンロールの魂 | 로큰롤 고스트 |
