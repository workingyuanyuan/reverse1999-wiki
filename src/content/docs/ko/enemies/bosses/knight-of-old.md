---
title: "지난 날의 기사"
description: "지난 날의 기사는 메아리의 섬에 등장하며 현실 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Knight of Old"
  - "舊日騎士"
  - "旧日骑士"
  - "在りし日の騎士"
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
| 영감 | 영혼 |
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 새 시대 선언자 SP-2 | 메아리의 섬 | 통찰III 50레벨 | 814,320 |

## 스킬

### 패시브

**맹공**: 적군이 \[속성 감소\] \[상태 이상\] \[제어\] 중일 시 대상에게 주는 피해 50% 증가.

**타격**: 공격 시 자신의 현재 HP 10% 감소, 자신이 \[과거의 재현\] 1스택 획득. 또한 추가로 최대 HP×10%의 고정 피해 부여. 공격 주 목표가 보호막 보유 시 이번 공격이 주는 피해 50% 감소

**구조 요청**: 턴 시작 시 자신의 HP가 50%보다 낮을 경우, 기사 하인 소환(필드에 최대 2명까지 존재할 수 있습니다)

### 주문

**정의 · 1단계**: 단일 공격, 180%의 현실 피해를 줌.

목표를 처치한 경우, 자신의 열정 +1

**정의 · 2단계**: 단일 공격, 250%의 현실 피해를 줌.

목표를 처치한 경우, 자신의 열정 +2

**영광 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**영광 · 2단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌. 자신의 열정 +1

### 최종 술식

**서기 778년 후**: 광역 공격, 모든 적군에게 600%의

현실 피해를 줌. 임의 목표를 처치한

경우, 모든 아군에게 \[격앙\] 1스택

부여, 자신에게 \[격앙\] 1스택 추가

부여.

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **과거의 재현**: 피해 보너스 +10%, 피해 감면 +5%(중첩 가능)
- **격앙**: 공격 시 피해 보너스 +50%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Knight of Old | 旧日骑士 | 舊日騎士 | 在りし日の騎士 | 지난 날의 기사 |
