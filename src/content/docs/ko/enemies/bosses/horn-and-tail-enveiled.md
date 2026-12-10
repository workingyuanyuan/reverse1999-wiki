---
title: "뿔과 꼬리의 허상"
description: "뿔과 꼬리의 허상은 무의식 영역에 등장하며 현실 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Horn and Tail Enveiled"
  - "角與尾的虛像"
  - "角与尾的虚像"
  - "角と尻尾の虚像"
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
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 51회차 EX-7 · 전투 2 | 무의식 영역 | 통찰III 45레벨 | 441,063 |

## 소개

> 특별한 의식의 화신들. 짙은 안개에 싸여 분간할 수 없는 모습으로 나타난다.
>
> 그 형태는 신자들이 경의를 표하는 토템과 같고, 밤에는 썩어가는 형태와 같다. 목동의 신의 미로에서 태어나 타락과 죄의 한가운데서 구원을 찾는다.

## 스킬

### 패시브

**추가적인 대우**: 턴 시작 시 가장 왼쪽 적군 캐릭터에게 \[사로잡힘\] 1회 시전, 자신의 열정 +1

**의식 주목**: 적군 턴 시작 시 이전 턴 1번째로 주문을 사용한 적군 캐릭터에게 \[탄로\] 부여, 1턴간 지속

**파생된 숭배**: 열정 감소 면역. 광역 공격을 받을 시 받는 피해 70% 감소. 광역 공격을 3회 받을 때마다 1단계 주문1을 1회 시전해 공격

### 주문

**가시덤불 핥기 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. \[탄로\] 상태의 목표 우선 공격, 공격 후 대상에게 전방으로 3칸 이동, 또한 대상에게 \[중상\] 상태 부여, 3턴간 지속

**사로잡힘 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 목표가 \[미혹\]을 보유한 경우 250%의 현실 피해를 추가로 줌. 아닐 경우 공격 후 대상이 \[미혹\] 상태에 빠짐, 4턴간 지속. 직접 시전하지 않음

### 최종 술식

**함께, 심연으로**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 공격 후 목표의 열정 -5, 또한 랜덤 목표를 앞으로 2칸 이동. 목표가 \[미혹\] 상태일 경우 목표에게 대상 공격력 200%의 HP 회복

## 상태

- **사로잡힘**: 단일 공격, 200%의 현실 피해를 줌, 목표가 \[미혹\]을 보유한 경우 250%의 현실 피해를 추가로 줌. 아닐 경우 공격 후 대상이 \[미혹\] 상태에 빠짐, 4턴간 지속. 직접 시전하지 않음
- **탄로**: 피해 감면 -25%, \[가시덤불 핥기\]의 공격 목표가 됨
- **중상**: 받는 치료 효과 -50%
- **미혹**: 피해 감면 -40%, 피해 보너스 +40%, 열정 감소 면역
- **가시덤불 핥기**: 단일 공격, 200%의 현실 피해를 줌. \[탄로\] 상태의 목표 우선 공격, 공격 후 대상에게 전방으로 3칸 이동, 또한 대상에게 \[중상\] 상태 부여, 3턴간 지속

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Horn and Tail Enveiled | 角与尾的虚像 | 角與尾的虛像 | 角と尻尾の虚像 | 뿔과 꼬리의 허상 |
