---
title: "칼을 든 자"
description: "칼을 든 자는 무의식 영역에 등장하며 정신 피해를 주는 야수 및 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Sword Bearer"
  - "執劍之人"
  - "执剑之人"
  - "剣を持つ者"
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
| 영감 | 야수, 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP |
| --- | --- | --- | --- | --- |
| 48회차 EX-6 · 전투 2 | 무의식 영역 | 야수 | 통찰III 20레벨 | 324,750 |
| 63회차 EX-6 · 전투 2 | 무의식 영역 | 나무 | 통찰III 20레벨 | 354,750 |

## 소개

> 날카로운 칼을 든 판사.
>
> 눈에는 눈, 이에는 이. 그녀와 그녀의 어깨에 있는 불꽃은 모두 이를 확신했다.

## 스킬

### 패시브

**테미스의 검**: 공격 시 자신의 HP 비율이 목표보다 높을 경우, 공격 30% 증가. 자신의 HP 비율이 목표보다 낮을 경우, 흡혈률 60% 증가.

**테미스의 저울**: 턴 종료 시 최대 HP를 25% 잃을 때마다 다음 턴 행동 횟수 +1

**맹인**: 피해를 줄 때마다 \[의심\] 1스택 획득. 정신 피해를 입을 때마다 \[의심\] 1스택 획득. \[의심\] 10스택 달성 후 \[망설임\]으로 전환, 1턴간 지속.

**제어 면역**: \[제어\]의 영향을 받지 않음.

### 주문

**강권 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**강권 · 2단계**: 단일 공격, 200%의 정신 피해를 줌.

자신 공격×50%의 추가 고정 피해를 줌.

### 최종 술식

**남다른 심판관**: 단일 공격, 자신의 모든 \[속성 감소\] \[상태 이상\] \[제어\] 해제 후 1턴간 \[면역\] 상태 진입. 목표에게 400%의 정신 피해 부여. 추가로 공격×100%의 고정 피해를 줌

## 상태

- **의심**: 피해 감면 -5%(중첩 가능, 최대 10스택, 해제 불가)
- **망설임**: 행동 불가, 피해 감면 -50%, 면역 무시.
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **면역**: \[속성 감소\] \[상태 이상\] \[제어\]의 영향을 받지 않음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Sword Bearer | 执剑之人 | 執劍之人 | 剣を持つ者 | 칼을 든 자 |
