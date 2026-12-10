---
title: "시끄러운 유령"
description: "시끄러운 유령은 무의식 영역에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Noisy Spirit"
  - "吵鬧的幽靈"
  - "吵闹的幽灵"
  - "騒がしい幽霊"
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
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 54회차 EX-5 · 전투 2 | 무의식 영역 | 통찰III 10레벨 | 51,548 |

## 소개

> 주의를 끌려는 유령.
>
> 가구가 저절로 움직이고, 수도꼭지는 항상 잠겨 있지 않았으며, 시계는 잘못된 시간에 울리곤 했다... 이건은 분명 조직범죄였다.

## 스킬

### 패시브

**착한 아이**: 전투 진입 시 2턴간 \[은폐\] 상태 진입(최대 1회 발동)

**착한 아이Ⅱ**: 전투 진입 시 피해 회복 10% 증가.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**나쁜 장난 · 1단계**: 단일 공격, 160%의 정신 피해를 줌.

이번 공격의 방어 무시율 30% 증가.

**나쁜 장난 · 2단계**: 단일 공격, 240%의 정신 피해를 줌.

이번 공격의 방어 무시율 30% 증가.

**귓속말 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**귓속말 · 2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상의 정신 방어 25% 감소, 2턴간 지속.

### 최종 술식

**햇빛은 따뜻하지 않아**: 자신 카운터, \[도발\] 상태 진입, 받는

피해 20% 감소, 피해 회복 20% 증가,

3턴간 지속. 1턴간 \[은폐\] 상태 진입.

## 상태

- **은폐**: 최종 술식이 아닌 현실 피해 공격을 회피.
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.
- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Noisy Spirit | 吵闹的幽灵 | 吵鬧的幽靈 | 騒がしい幽霊 | 시끄러운 유령 |
