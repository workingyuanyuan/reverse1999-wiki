---
title: "촉야 대장"
description: "촉야 대장은 메아리의 섬 및 무의식 영역에 등장하며 정신 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "촉야 대장의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Zhuye Chief"
  - "燭夜魁首"
  - "烛夜魁首"
  - "燭夜の頭領"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerConfig.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerEpisodeMo.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 천체 |
| 피해 유형 | 정신 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/), [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 산귀 8 | 메아리의 섬 | 통찰III 30레벨 | 185,791 | 1 |
| 53회차 EX-6 · 전투 2 | 무의식 영역 | 통찰III 20레벨 | 82,421 | 2 |
| 55회차 EX-5 · 전투 2 | 무의식 영역 | 통찰III 10레벨 | 52,822 | 2 |

## 소개

> 모든 주막의 악몽, 가는 곳마다 술이 남지 않는다.
>
> 좋은 술을 제외하고, 그를 깨울 수 있는 건 존재하지 않는다.

## 스킬 세트 1

산귀 8 · 메아리의 섬

### 패시브

**타기Ⅲ**: 1단계 주문 공격을 받을 시 자신의 열정 +5 및 \[열정 보호\] 획득, 2턴간 지속

**거대한 힘**: 행동 후 \[축력\] 3스택 획득, 9스택 누적 후 \[순간 화력\] 획득. 2/3단계 주문 공격을 받으면 \[축력\] 2/3스택을 잃음. 해당 턴에 행동하지 않은 경우, \[축력\]을 전부 잃음

### 주문

**추락의 날개 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 1명 이상의 목표가 \[중독\] 상태인 경우, 30%의 추가 정신 피해를 줌.

**추락의 날개 · 2단계**: 광역 공격, 적군 2명에게 140%의 정신 피해를 줌. 1명 이상의 목표가 \[중독\] 상태일 경우 30%의 정신 피해를 추가로 줌.

**들려오는 긴 울음 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 1명 이상의 목표가 \[중독\] 상태인 경우, 1단계 주문-추락의 날개를 추가로 사용하여 1회 추격.

**들려오는 긴 울음 · 2단계**: 광역 공격, 적군 2명에게 140%의 정신 피해를 줌. 1명 이상의 목표가 \[중독\] 상태인 경우, 1단계 주문-추락의 날개를 추가로 사용하여 1회 추격.

### 최종 술식

**깃, 깃, 깃!**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 공격 후 즉시 모든 캐릭터의 \[중독\] 효과 결산.

## 스킬 세트 2

53회차 EX-6 · 전투 2 · 무의식 영역, 55회차 EX-5 · 전투 2 · 무의식 영역

### 주문

**추락의 날개 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 1명 이상의 목표가 \[중독\] 상태인 경우, 30%의 추가 정신 피해를 줌.

**추락의 날개 · 2단계**: 광역 공격, 적군 2명에게 140%의 정신 피해를 줌. 1명 이상의 목표가 \[중독\] 상태일 경우 30%의 정신 피해를 추가로 줌.

**들려오는 긴 울음 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 1명 이상의 목표가 \[중독\] 상태인 경우, 1단계 주문-추락의 날개를 추가로 사용하여 1회 추격.

**들려오는 긴 울음 · 2단계**: 광역 공격, 적군 2명에게 140%의 정신 피해를 줌. 1명 이상의 목표가 \[중독\] 상태인 경우, 1단계 주문-추락의 날개를 추가로 사용하여 1회 추격.

### 최종 술식

**깃, 깃, 깃!**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 공격 후 즉시 모든 캐릭터의 \[중독\] 효과 결산.

## 상태

- **열정 보호**: 열정 감소 면역.
- **축력**: 9스택 누적 시 \[순간 화력\]으로 변경, 피해 대폭 강화
- **순간 화력**: 방어 무시율, 치명타율 50% 증가, \[제어\]의 영향을 받지 않음(해제 불가)
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Zhuye Chief | 烛夜魁首 | 燭夜魁首 | 燭夜の頭領 | 촉야 대장 |
