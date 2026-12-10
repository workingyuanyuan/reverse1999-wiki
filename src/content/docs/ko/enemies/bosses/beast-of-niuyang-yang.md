---
title: "축양의 야수·양"
description: "축양의 야수·양은 메아리의 섬에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Beast of Niuyang · Yang"
  - "杻陽之獸·陽"
  - "杻阳之兽·阳"
  - "杻陽の獣・陽"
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
| 산귀 10 | 메아리의 섬 | 통찰III 40레벨 | 308,337 |

## 소개

> 신화 속 야수와 비슷한 모양새의 피조물.
>
> 긴 세월 속, 불빛과 연기 속의 사람들은 드디어 불씨를 얻어 이곳에 그의 사당을 세웠다.

## 스킬

### 패시브

**자동 반격Ⅱ**: 피해 감면 40% 증가, 받는 고정 피해 40% 증가. 주 목표로 1/2단계 주문 공격을 받은 후 1단계 \[불길 속으로\]를 사용해 반격

**타오르는 육신**: 1/2/3단계 주문 공격을 받을 시 자신은 2/1/0 열정 획득, 공격자는 0/1/2 열정 획득

**활동 관절**: 공격 시 피해 보너스 30% 증가. 자신이 3개 이상의 \[중독\]을 보유한 경우, 공격 시 피해 보너스 60% 감소

### 주문

**불길 속으로 · 1단계**: 단일 공격, 180%의 현실 피해를 줌. 목표가 \[작열\] 상태일 경우 목표에게 1턴간 \[무장 해제\] 상태 부여.

**불길 속으로 · 2단계**: 단일 공격, 210%의 현실 피해를 줌. 목표가 \[작열\] 상태일 경우 목표에게 1턴간 \[무장 해제\] 상태 부여.

**꺼지지 않는 끝불 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 목표가 \[작열\] 상태인 경우, 목표에게 \[나약\] 1스택 부여.

**꺼지지 않는 끝불 · 2단계**: 광역 공격, 적군 2명에게 140%의 현실 피해를 줌. 목표가 \[작열\] 상태인 경우, 목표에게 \[나약\] 1스택 부여.

### 최종 술식

**타오를 불씨**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. 명중 시 목표에게 \[작열\] 2스택 부여.

## 상태

- **불길 속으로**: 단일 공격, 180%의 현실 피해를 줌. 목표가 \[작열\] 상태일 경우 목표에게 1턴간 \[무장 해제\] 상태 부여.
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **작열**: 공격 +5%, 턴 종료 시 자신 최대 HP 8%의 고정 피해를 받음(효과 중첩 가능, 축양의 야수·음에게 주문 사용 후 제거).
- **무장 해제**: 공격 유형 일반 주문 사용 불가.
- **나약**: 공격받을 시 피해 감면 -50%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Beast of Niuyang · Yang | 杻阳之兽·阳 | 杻陽之獸·陽 | 杻陽の獣・陽 | 축양의 야수·양 |
