---
title: "봄·루살키"
description: "봄·루살키는 메아리의 섬에 등장하며 현실 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Spring · Mavka"
  - "春·露薩爾姬"
  - "春·露萨尔姬"
  - "マフカ・春"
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
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 원시적 기쁨 SP-1 | 메아리의 섬 | 통찰III 50레벨 | 313,146 |

## 소개

> 나무 속성 영감 크리터,
>
> 비에 젖은 여성이다.
>
> 사람들이 그 기이한 꽃향기를
>
> 맡았을 때는 이미 너무 늦어버린 뒤다.

## 스킬

### 패시브

**사계절**: 전투 진입 시 술진 \[사계절\] 발동, 4턴간 지속. 5턴 시작 시마다 술진 \[사계절\]에 없는 경우 \[사계절\] 다시 4턴간 발동

**봄의 탄생**: 공격 후 목표에게 3턴간 \[중독\] 1스택 부여, 턴 종료 시 사용자 공격×30%의 고정 피해를 받음. 술진 \[사계절\]에 있는 경우 1스택 추가 부여

### 주문

**비원·나무 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 이번

공격의 방어 무시율 40% 증가.

**징계·나무 · 1단계**: 광역 공격, 적군 2명에게 80%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌.

### 최종 술식

**모두를 잃은 춤·나무**: 광역 공격, 모든 적군에게 350%의 현실 피해를 줌. 명중 시 즉시 목표의 \[중독\] 상태 결산.

## 상태

- **사계절**: 술진: 피해 회복 +20%, 공격력 +10%, 방어 무시율 +20%, 치명타 피해 +30%. 턴 종료 시 \[흐르는 사계절\] 1스택 획득. 턴 시작 시 \[흐르는 사계절\] 4스택을 보유한 경우 모두 소모하고 즉시 최종 술식 시전
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **흐르는 사계절**: 4스택까지 중첩 후 턴 시작 시 최종 술식 시전

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Spring · Mavka | 春·露萨尔姬 | 春·露薩爾姬 | マフカ・春 | 봄·루살키 |
