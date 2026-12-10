---
title: "수탉 호위병"
description: "수탉 호위병은 무의식 영역에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "White Rooster Guardian"
  - "白公雞衛士"
  - "白公鸡卫士"
  - "白いおんどりの守護者"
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
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 31회차 EX-6 · 전투 2 | 무의식 영역 | 통찰III 20레벨 | 108,076 |
| 32회차 EX-6 · 전투 2 | 무의식 영역 | 통찰III 20레벨 | 108,076 |

## 소개

> 구체화된 금기. ‘흰 수탉을 만지지 말라’는 규칙에서 비롯되었다.
>
> 이곳에 기사가 검을 들고 서있다. 그것은 낯설고 조용하며, 집요하고 융통성이 없다. 당신은 그것을 통과할 수 있는 유일한 방법을 알고 있다.

## 스킬

### 패시브

**용맹한 울음**: 턴 종료 시 HP 비율이 자신보다 낮은 아군이 있을 경우 1턴간 \[도발\] 상태 진입. 이후 모든 아군 HP를 같은 비율로 분배

**붉은 관의 기사**: 현실 공격을 받을 시 받는 피해 30% 감소 및 공격자에게 주문 반격 1단계 시전. 정신 피해를 받으면 자신의 \[도발\] 해제

### 주문

**방위의 방패 · 1단계**: 단일 공격, 목표의 \[속성 증가\] \[버프 상태\] \[카운터\] 해제 후 200%의 현실 피해를 줌.

**규칙의 검 · 1단계**: 광역 공격, 적군 2명에게 150%의 현실 피해를 줌. 이후 자신의 열정 +1

### 최종 술식

**우렁찬 선언**: 자신 강화, \[도발\] \[백색의 호위병\] 상태 진입, 영구 지속

## 상태

- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **카운터**: 지속적인 카운터 상태 부여, 공격받을 시 효과 발동.
- **백색의 호위병**: 공격 15% 증가, 현실 방어 30% 증가, 흡혈률 30% 증가, \[제어\]의 영향을 받지 않음, 열정 획득 불가
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| White Rooster Guardian | 白公鸡卫士 | 白公雞衛士 | 白いおんどりの守護者 | 수탉 호위병 |
