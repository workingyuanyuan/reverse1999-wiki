---
title: "건물 꼭대기"
description: "건물 꼭대기는 무의식 영역에 등장하며 현실 피해를 주는 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "The Peak"
  - "大廈的頂點"
  - "大厦的顶点"
  - "ビルの頂点"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 49회차 EX-6 · 전투 1 | 무의식 영역 | 통찰III 20레벨 | 128,815 |

## 소개

> 그녀는 항상 어려운 시기에 최선의 대응책을 찾는다. 그녀의 말에 따르면... 파도가 커질수록 정점에 다다를 가능성이 높으니까.

## 스킬

### 패시브

**겨울 시기**: 전투 시작 및 턴 종료 시 \[빙결\] 상태 진입. 자신이 \[빙결\] 상태일 시 피해 감면 +15%.

**새로운 수단**: 2턴 시작 시마다 \[빙결\] 상태일 경우 자신에게 \[총력\] 1스택 부여(중첩 가능). \[빙결\] 상태가 아닐 경우 \[새로운 파도\] 시전.

**설교자**: 전투 입장 시 자신의 열정 +5.

### 주문

**오랜 관념 · 1단계**: 단일 공격, 120%의 현실 피해를 줌.

자신 현실 방어×80%의 추가 고정

피해를 줌.

**오랜 관념 · 2단계**: 단일 공격, 180%의 현실 피해를 줌.

자신 현실 방어×120%의 추가 고정

피해를 줌. 공격 후 자신이 \[보호막\]

중인 경우, 자신의 열정 +1

**새로운 파도 · 1단계**: 광역 강화, 모든 아군이 사용자

현실 방어×150%의 보호막 획득,

2턴간 지속.

**새로운 파도 · 2단계**: 광역 강화, 모든 아군이 사용자

현실 방어×225%의 보호막 획득,

2턴간 지속.

### 최종 술식

**미래는 가까이에**: 자신 카운터, \[도발\] \[팽 파트너\]

상태 진입, 제어 면역 및 공격받은 후

반격,100%의 현실 피해와 현실 방어

×100%의 고정 피해를 줌,

2턴간 지속.

## 상태

- **빙결**: 행동 불가, 정신 피해 공격을 받은 후 해제.
- **총력**: 주는 피해 5% 증가(중첩 가능, 최대 50스택 중첩, 해제 불가).
- **새로운 파도**: 광역 강화, 모든 아군이 사용자

  현실 방어×225%의 보호막 획득,

  2턴간 지속.
- **보호막**: 지속시간 동안 피해 1회 방어.
- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **팽 파트너**: \[제어\]의 영향을 받지 않음. 공격받을 시 반격, 해당 반격은 1회 추가 행동으로 간주.
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| The Peak | 大厦的顶点 | 大廈的頂點 | ビルの頂点 | 건물 꼭대기 |
