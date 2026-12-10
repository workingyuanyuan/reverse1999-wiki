---
title: "침묵의 피아니스트"
description: "침묵의 피아니스트는 무의식 영역에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Silent Pianist"
  - "緘默鋼琴師"
  - "缄默钢琴师"
  - "沈黙のピアニスト"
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
| 49회차 EX-5 · 전투 2 | 무의식 영역 | 통찰III 10레벨 | 80,683 |

## 소개

> 그는 손가락을 두드리며 생각에 잠겨 있다. 누가 음악을 말로 표현할 수 없다고 했던가?

## 스킬

### 패시브

**완고**: HP를 10% 잃을 때마다

받는 피해 5% 감소.

**포겟미낫**: 공격받은 후 HP가 50%보다 낮을 시 잃은 HP의 50% 회복, \[복수 인형\] 상태 진입(최대 1회 발동)

**연속 행동Ⅰ**: 행동 횟수 +1

**슬픈 협주Ⅱ**: 턴 시작 시 자신이 보유한 \[속성 증가\] \[버프 상태\] 1개당 \[음률\] 1스택 획득, 하지만 최종 술식 공격을 받았을 시 자신의 모든 \[속성 증가\] \[버프 상태\] 해제.

**서곡**: 필드에 다른 아군이 없을 시 1회 행동할 때마다 \[음률\] 3스택 획득.

### 주문

**심연의 악장 · 1단계**: 단일 공격, 100%의 정신 피해를 줌.

자신이 보유한 \[속성 증가\]

\[버프 상태\]가 2개 이상인 경우,

대상에게 1턴간 \[석화\] 상태 부여.

**심연의 악장 · 2단계**: 단일 공격, 150%의 정신 피해를 줌.

자신이 보유한 \[속성 증가\]

\[버프 상태\]가 2개 이상인 경우,

대상에게 1턴간 \[석화\] 상태 부여,

\[나약\] 1스택 부여.

**공허의 악장 · 1단계**: 광역 공격, 적군 2명에게 135%의

정신 피해를 줌. 자신이 보유한

\[속성 증가\] \[버프 상태\] 1개당

15%의 추가 정신 피해를 줌.

**공허의 악장 · 2단계**: 광역 공격, 적군 2명에게 200%의

정신 피해를 줌. 자신이 보유한

\[속성 증가\] \[버프 상태\] 1개당

25%의 추가 정신 피해를 줌.

### 최종 술식

**지옥에서 본 천국**: 광역 공격, 모든 적군에게 240%의 정신 고정 피해를 줌. 명중 시 대상에게 3턴간 \[부식\] 상태 부여. 턴 종료 시마다 현재 HP 35%의 고정 피해를 받음, 받는 피해는 사용자 최대 HP의 35%를 초과하지 않음.

## 상태

- **복수 인형**: 피해 보너스 +30%, 흡혈률 +30%, 행동 후 현재 HP의 15%를 잃음(해제 불가)
- **음률**: 피해 보너스 2% 증가, 중첩 가능
- **석화**: 행동 불가, 현실 피해 공격을 받은 후 해제.
- **나약**: 공격받을 시 피해 감면 -50%(적용 후 1스택 감소)
- **부식**: 턴 종료 시 현재 HP에 따른 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Silent Pianist | 缄默钢琴师 | 緘默鋼琴師 | 沈黙のピアニスト | 침묵의 피아니스트 |
