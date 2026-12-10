---
title: "‘흔들리지 않는 자’"
description: "‘흔들리지 않는 자’은(는) 각성 영역에 등장하며 현실 피해를 주는 지능 및 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "\"Mountain\""
  - "“不可撼動者”"
  - "“不可撼动者”"
  - "「動かざる者」"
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
| 영감 | 지능, 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP |
| --- | --- | --- | --- | --- |
| 9회차 EX-3 · 전투 2 | 각성 영역 | 지능 | 통찰III 20레벨 | 506,734 |
| 20회차 EX-3 · 전투 2 | 각성 영역 | 나무 | 통찰III 20레벨 | 506,734 |

## 소개

> 코스모스 교단의 현자. 단서에 따르면 그렇다.
>
> 어떤 영웅의 전설이든 최고봉에 다다르면 오랫동안 기다려 온 냉혹하고 강하며 거만한 상대에 맞서게 된다. 이 코스모스 교단의 성자는 그의 모든 날개가 잘렸음에도 불구하고 자신의 실력에 대해서는 단 한 치의 의심도 없다. 그러니 이제 그를 쓰러뜨려 여정을 이어가 보자.

## 스킬

### 패시브

**원망-도살자**: 처음으로 치명적인 피해를 받을 시, 자신의 \[속성 감소\] \[상태 이상\] \[제어\] 해제, 또한 해당 턴에서 \[면역\] 획득, 자신의 최대 HP 100% 회복, 이후 턴 시작 시마다 \[블러드 헌팅\] 2스택 획득

**핏빛 열광**: \[블러드 헌팅\] 상태일 시 주는 피해 30% 증가

### 주문

**두개골 수술 · 1단계**: 단일 공격, 100%의 현실 피해를 줌. 명중 시 대상에게 \[출혈\] 상태 부여, 1턴간 지속

**두개골 수술 · 2단계**: 단일 공격, 100%의 현실 피해를 줌. 명중 시 대상에게 \[출혈\] 상태 부여, 2턴간 지속

**피의 교수형 · 1단계**: 단일 공격, 175%의 현실 피해를 줌. 목표가 \[상태 이상\]인 경우, 이번 공격의 주는 피해 30% 증가

**피의 교수형 · 2단계**: 단일 공격, 225%의 현실 피해를 줌. 목표가 \[상태 이상\]인 경우, 이번 공격의 주는 피해 30% 증가

### 최종 술식

**광증 증후군**: 단일 공격, 450%의 현실 피해를 줌. 자신에게 \[블러드 헌팅\] 2스택 부여

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **면역**: \[속성 감소\] \[상태 이상\] \[제어\]의 영향을 받지 않음.
- **블러드 헌팅**: 공격받을 시 공격자에게 주문-두개골 수술 1회 시전(적용 후 1스택 감소)
- **출혈**: 행동 후 사용자 공격×100%의 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| "Mountain" | “不可撼动者” | “不可撼動者” | 「動かざる者」 | ‘흔들리지 않는 자’ |
