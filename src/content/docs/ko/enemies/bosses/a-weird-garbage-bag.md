---
title: "기이한 쓰레기봉투"
description: "기이한 쓰레기봉투는 3RD 및 각성 영역에 등장하며 정신 피해를 주는 천체 및 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "기이한 쓰레기봉투의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "A Weird Garbage Bag"
  - "奇異的錫箔垃圾袋"
  - "奇异的锡箔垃圾袋"
  - "奇妙なゴミ袋"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekWalk_2HeartResultView.lua(각성 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 천체, 암석 |
| 피해 유형 | 정신 |
| 등장 챕터 | [3RD 아무것도 아닌 이야기](/ko/enemies/3rd/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 3RD-03 | 스토리 모드 | 천체 | 통찰I 10레벨 | 12,203 | 1 |
| 3RD-03 | 하드 모드 | 천체 | 통찰I 30레벨 | 16,709 | 1 |
| 6회차 EX-4 · 전투 1 | 각성 영역 | 암석 | 통찰III 45레벨 | 711,172 | 2 |
| 17회차 EX-4 · 전투 2 | 각성 영역 | 암석 | 통찰III 45레벨 | 901,172 | 3 |
| 18회차 EX-3 · 전투 1 | 각성 영역 | 암석 | 통찰III 20레벨 | 501,172 | 3 |

## 소개

> 재활 센터에 있는 은박 쓰레기봉투,
>
> 내열성이 우수하다.
>
> 나름의 정체성이 있는 쓰레기봉투는
>
> 흔한 물건일지도 모른다.
>
> 어떻게 혼자서 봉투의 매듭을 짓는지
>
> 궁금하다.

## 스킬 세트 1

3RD-03 · 스토리 모드, 3RD-03 · 하드 모드

### 패시브

**봉투 안 승리욕**: \[침묵\] 상태인 적군 공격 시 주는 피해 20% 증가.

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**꼼짝 마! · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**다가오지 마! · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

### 최종 술식

**위대한!**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[침묵\] 상태 부여

## 스킬 세트 2

6회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**봉투 안 승리욕**: \[침묵\] 상태인 적군 공격 시 주는 피해 20% 증가.

**연속 행동Ⅰ**: 행동 횟수 +1

**경고의 꿈**: 턴 시작 시 각성 한계 중일 경우 나머지 아군 캐릭터의 현실 방어 +25%, 정신 방어 +25%, 2턴간 지속

### 주문

**꼼짝 마! · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**다가오지 마! · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

### 최종 술식

**위대한!**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[침묵\] 상태 부여

## 스킬 세트 3

17회차 EX-4 · 전투 2 · 각성 영역, 18회차 EX-3 · 전투 1 · 각성 영역

### 패시브

**봉투 안 승리욕**: \[침묵\] 상태인 적군 공격 시 주는 피해 20% 증가.

### 주문

**꼼짝 마! · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**다가오지 마! · 1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

### 최종 술식

**위대한!**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[침묵\] 상태 부여

## 상태

- **침묵**: 버프, 디버프, 치료, 카운터 유형 일반 주문 사용 불가.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| A Weird Garbage Bag | 奇异的锡箔垃圾袋 | 奇異的錫箔垃圾袋 | 奇妙なゴミ袋 | 기이한 쓰레기봉투 |
