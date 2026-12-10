---
title: "참나무 털나방"
description: "참나무 털나방은 각성 영역에 등장하며 현실 피해를 주는 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Oak Processionary Moth"
  - "櫟列隊蛾"
  - "栎列队蛾"
  - "チャドクガ"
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
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 4회차 EX-2 · 전투 2 | 각성 영역 | 통찰III 1레벨 | 79,793 |

## 소개

> 식물, 미화원, 의사들의 악몽인 털북숭이 나방,
>
> 나방을 만나게 되면 어떻게 대처해야 하는지
>
> 교과서에는 나와 있지 않지만 긴장할 필요 없다.
>
> 간호사들의 솜씨가 매우 능숙하니까.

## 스킬

### 패시브

**흡혈 욕구**: 자신이 보유한 \[속성 감소\]

\[상태 이상\] \[제어\] 1개당

흡혈률 20% 증가.

### 주문

**자극적인 솜털 · 1단계**: 단일 공격, 160%의 현실 피해를 줌.

목표의 HP가 50%보다 높을 경우,

60%의 추가 현실 피해를 줌.

**자극적인 솜털 · 2단계**: 단일 공격, 240%의 현실 피해를 줌.

목표의 HP가 50%보다 높을 경우,

90%의 추가 현실 피해를 줌.

**흡혈 공격 · 1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 이번 공격의 흡혈률

20% 증가.

**흡혈 공격 · 2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 이번 공격의 흡혈률

20% 증가.

### 최종 술식

**부패의 근원**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 대상에게 \[마비\] 1스택 부여.

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Oak Processionary Moth | 栎列队蛾 | 櫟列隊蛾 | チャドクガ | 참나무 털나방 |
