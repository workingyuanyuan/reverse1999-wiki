---
title: "조석의 여왕"
description: "조석의 여왕은 메아리의 섬에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Queen of Tides"
  - "潮汐女王"
  - "潮汐の女王"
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
| 천체의 흉조 SP-2 | 메아리의 섬 | 통찰III 50레벨 | 574,101 |

## 소개

> 푸른 피가 흐르는 영생자.
>
> 전해지는 이야기에 따르면 그녀는 바닷속 미지의 존재와 거래해 영원한 삶을 얻었다고 한다. 그 대가는 아무도 모르며, 이에 관심 있는 사람도 없다.

## 스킬

### 패시브

**백 년의 고독함**: \[출혈\] \[부식\] \[중독\] 면역. 턴 시작 시마다 자신에게 \[장생의 피\] 1스택 부여, \[장생의 피\]: 주는 피해 3% 증가, 피해 회복 3% 증가(해제 불가, 효과 중첩 가능, 최대 5스택 중첩)

**만조와 간조**: HP가 50%보다 높을 경우 공격 시 방어 무시율 25% 증가. HP가 50%보다 낮을 경우 공격 시 흡혈률 25% 증가. 최종 술식 공격 시 획득하는 방어 무시율/흡혈률 2배

**바다의 활력**: 행동 후마다 \[바다의 활력\] 2스택 획득. 턴 종료 시 최대 HP를 15% 잃을 때마다 \[바다의 활력\] 1스택 획득. 치명타 받은 후 \[바다의 활력\] 1스택 소모, 자신의 열정 +1

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**생기 있는 가방 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. 이번 공격으로 자신의 공격 50%의 고정 피해를 줌

**골동품 부채 · 1단계**: 광역 공격, 적군 2명에게 150%의 현실 피해를 줌. 이번 공격으로 자신의 공격 30%의 고정 피해를 줌

### 최종 술식

**엑서터의 놀라운 소문**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. 이번 공격의 흡혈률 30% 증가

## 상태

- **출혈**: 행동 후 사용자 공격×100%의 고정 피해를 받음.
- **부식**: 턴 종료 시 현재 HP에 따른 고정 피해를 받음.
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **장생의 피**: 피해 보너스와 피해 회복 소량 증가.
- **바다의 활력**: 주는 고정 피해 10% 증가, 피해 감면 10% 증가. \[제어\] 상태 해제 및 면역(최대 8스택 중첩, 해제 불가)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Queen of Tides | 潮汐女王 | 潮汐女王 | 潮汐の女王 | 조석의 여왕 |
