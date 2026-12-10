---
title: "파파라치 유령"
description: "파파라치 유령은 무의식 영역에 등장하며 정신 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Videographer Spirit"
  - "跟拍的幽靈"
  - "跟拍的幽灵"
  - "撮影者の幽霊"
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
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 61회차 EX-6 · 전투 1 | 무의식 영역 | 통찰III 20레벨 | 187,679 |

## 소개

> 군중 사이를 누비는 유령.
>
> 두 발이 공중에 떠 있다. 살아생전에는 이렇게 홀가분하지 않았다.

## 스킬

### 패시브

**새로운 촬영**: 2턴 시작 시마다 1턴간 \[은현\] 상태 진입.

**새로운 촬영Ⅲ**: 자신이 \[은현\] 상태일 시 방어 무시율 30% 증가.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**방관자 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**방관자 · 2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[실명\] 상태 부여.

**목격자 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**목격자 · 2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상의 열정 -1

### 최종 술식

**값비싼 사진**: 광역 공격, 모든 적군에게 300%의

정신 피해를 줌. 다른 아군이 \[은현\]

상태 진입, 1턴간 지속.

## 상태

- **은현**: 현실 피해에 공격받을 시 피해 감면 +50%
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.
- **실명**: 단일 공격 시 피해 보너스 -30%

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Videographer Spirit | 跟拍的幽灵 | 跟拍的幽靈 | 撮影者の幽霊 | 파파라치 유령 |

## 서비스별 차이

- 글로벌 클라이언트에서 61회차 EX-6 · 전투 1의 파파라치 유령 영감은 야수이다.
