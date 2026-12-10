---
title: "펠리시엔느"
description: "펠리시엔느는 무의식 영역에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Félicienne"
  - "費利西安"
  - "费利西安"
  - "フェリシエンヌ"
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
| 55회차 EX-6 · 전투 1 | 무의식 영역 | 통찰III 20레벨 | 183,159 |

## 소개

> ‘펠리시엔느’라는 이름의 영혼.
>
> 그녀는 스스로 육체를 만들어낼 수 없다. 때로는 자신이 환상이 아니라는 것조차 증명하지 못한다.

## 스킬

### 패시브

**절도는 영광이니**: 턴 시작 시 자신의 \[연소\] 스택이 5스택에 도달하면 최대 HP의 20% 감소

### 주문

**만 가지 보물의 에센스 · 1단계**: 단일 공격, 200%의 정신 피해를 줌. 공격 후 자신에게 \[총력\] 1스택 부여

**만 가지 보물의 에센스 · 2단계**: 단일 공격, 300%의 정신 피해를 줌. 공격 후 자신에게 \[총력\] 1스택 부여

## 상태

- **연소**: 받는 치료 효과 15% 감소(효과 중첩 불가). 턴 종료 시 보유자의 공격×4%에 해당하는 고정 피해를 줌(효과 중첩 가능, 최대 30스택 중첩. 모든 연소는 \[상태 이상\] 1개로 간주. 적용 후 스택 절반 차감).
- **총력**: 주는 피해 5% 증가(중첩 가능, 최대 50스택 중첩, 해제 불가).

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Félicienne | 费利西安 | 費利西安 | フェリシエンヌ | 펠리시엔느 |
