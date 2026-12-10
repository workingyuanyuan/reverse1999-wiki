---
title: "코스모스 교단 병사"
description: "코스모스 교단 병사는 각성 영역에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Cult Soldier"
  - "秩序神教士兵"
  - "コスモスの兵士"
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
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 7회차 EX-4 · 전투 1 | 각성 영역 | 통찰III 45레벨 | 530,206 |

## 소개

> 코스모스 교단에 복종하는 병사.
>
> 혼돈과 질서는 아득하지만, 데이모스의 분노는 아주 현실적이다.

## 스킬

### 패시브

**협력 경험**: 공격받을 시 존재하는 아군 1명당 받는 피해 15% 감소

**시선 집중**: \[암살\] 공격을 받은 후 다른 아군의 \[목격\] 증가(턴당 최대 1회 발동)

**질서를 위해**: 전투 진입 및 3턴 시작 시마다 자신에게 \[절대 질서\] 부여, \[암살\] 공격을 받은 후 해제

### 주문

**찌르기 · 1단계**: 단일 공격, 160%의 현실 피해를 줌. 목표가 \[속성 감소\] \[상태 이상\] \[제어\] 중인 경우, 추가로 80%의 현실 피해를 줌

**찌르기 · 2단계**: 단일 공격, 240%의 현실 피해를 줌. 목표가 \[속성 감소\] \[상태 이상\] \[제어\] 중인 경우, 추가로 80%의 현실 피해를 줌

**돌격 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[중상\] 상태 부여

**돌격 · 2단계**: 단일 공격, 300%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[중상\] 상태 부여

### 최종 술식

**질서의 정벌**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 목표에게 \[둔화\] 3스택 부여

## 상태

- **암살**: 공격 목표와의 치명타 기술 차이 100당 이번 공격으로 주는 최종 피해 추가로 5% 증가
- **목격**: \[암살\] 공격을 받을 시 받는 피해 50% 증가

  목격이 없거나 목격이 낮을 시 모든 공격에 \[암살\] 발동 가능

  목격이 중간 혹은 높을 시 받는 피해 30% 감소

  목격이 높을 시 최대 HP×30%의 \[보호막\] 획득, \[보호막\]이 파괴된 후 목격 초기화
- **절대 질서**: 마법 위력 40% 증가, 방어 무시율 30% 증가
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **중상**: 받는 치료 효과 -50%
- **둔화**: 받는 피해 50% 감소, 받는 추가 행동 피해 100% 증가(최대 1스택 존재)
- **보호막**: 지속시간 동안 피해 1회 방어.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Cult Soldier | 秩序神教士兵 | 秩序神教士兵 | コスモスの兵士 | 코스모스 교단 병사 |
