---
title: "강가의 폭도"
description: "강가의 폭도는 각성 영역에 등장하며 현실 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "강가의 폭도의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Riverbank Thug"
  - "河岸暴徒"
  - "川沿いの暴徒"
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
| 영감 | 암석, 지능, 영혼, 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 2회차 EX-2 · 전투 1 | 각성 영역 | 암석 | 통찰III 1레벨 | 79,179 | 1 |
| 4회차 EX-2 · 전투 1 | 각성 영역 | 지능 | 통찰III 1레벨 | 79,179 | 2 |
| 7회차 EX-3 · 전투 1 | 각성 영역 | 암석 | 통찰III 20레벨 | 122,170 | 1 |
| 8회차 EX-2 · 전투 2 | 각성 영역 | 영혼 | 통찰III 1레벨 | 79,284 | 3 |
| 12회차 EX-2 · 전투 2 | 각성 영역 | 암석 | 통찰III 1레벨 | 78,733 | 1 |
| 13회차 EX-2 · 전투 1 | 각성 영역 | 암석 | 통찰III 1레벨 | 78,733 | 1 |
| 14회차 EX-1 · 전투 1 | 각성 영역 | 천체 | 통찰II 35레벨 | 54,631 | 4 |
| 19회차 EX-3 · 전투 1 | 각성 영역 | 지능 | 통찰III 20레벨 | 122,170 | 2 |
| 21회차 EX-3 · 전투 1 | 각성 영역 | 지능 | 통찰III 20레벨 | 252,170 | 2 |

## 소개

> 강가 거주 지역에서 활약하는 폭도. 약탈을 통해 생계를 유지한다.
>
> 그들의 본성은 악하지 않지만, 도시는 여전히 그들을 받아들일 준비가 되어 있지 않다.

## 스킬 세트 1

2회차 EX-2 · 전투 1 · 각성 영역, 7회차 EX-3 · 전투 1 · 각성 영역, 12회차 EX-2 · 전투 2 · 각성 영역, 13회차 EX-2 · 전투 1 · 각성 영역

### 패시브

**오염**: 턴 종료 시 적군 랜덤 주문 1장이 \[폐기\] 효과 덮어쓰기

### 주문

**싸움 본능 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 1스택 부여, 2턴간 지속

**싸움 본능 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 2스택 부여, 2턴간 지속

**개방된 상처 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 1스택 부여, 2턴간 지속

**개방된 상처 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 2스택 부여, 2턴간 지속

### 최종 술식

**불안정한 감정**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 목표에게 \[중상\] 부여, 2턴간 지속

## 스킬 세트 2

4회차 EX-2 · 전투 1 · 각성 영역, 19회차 EX-3 · 전투 1 · 각성 영역, 21회차 EX-3 · 전투 1 · 각성 영역

### 패시브

**오염**: 턴 종료 시 적군 랜덤 주문 1장이 \[폐기\] 효과 덮어쓰기

### 주문

**싸움 본능 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 1스택 부여, 2턴간 지속

**싸움 본능 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 2스택 부여, 2턴간 지속

**개방된 상처 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 1스택 부여, 2턴간 지속

**개방된 상처 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 2스택 부여, 2턴간 지속

### 최종 술식

**불안정한 감정**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 목표에게 \[중상\] 부여, 2턴간 지속

## 스킬 세트 3

8회차 EX-2 · 전투 2 · 각성 영역

### 패시브

**오염**: 턴 종료 시 적군 랜덤 주문 1장이 \[폐기\] 효과 덮어쓰기

### 주문

**싸움 본능 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 1스택 부여, 2턴간 지속

**싸움 본능 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 2스택 부여, 2턴간 지속

**개방된 상처 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 1스택 부여, 2턴간 지속

**개방된 상처 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 2스택 부여, 2턴간 지속

### 최종 술식

**불안정한 감정**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 목표에게 \[중상\] 부여, 2턴간 지속

## 스킬 세트 4

14회차 EX-1 · 전투 1 · 각성 영역

### 패시브

**오염**: 턴 종료 시 적군 랜덤 주문 1장이 \[폐기\] 효과 덮어쓰기

### 주문

**싸움 본능 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 1스택 부여, 2턴간 지속

**싸움 본능 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 2스택 부여, 2턴간 지속

**개방된 상처 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 1스택 부여, 2턴간 지속

**개방된 상처 · 2단계**: 단일 공격, 150%의 현실 피해를 줌. 명중 시 목표에게 \[맹독 상처\] 2스택 부여, 2턴간 지속

### 최종 술식

**불안정한 감정**: 광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 명중 시 목표에게 \[중상\] 부여, 2턴간 지속

## 상태

- **폐기**: 주문 태그 덮어쓰기, 주문 사용 후 주문 1장 폐기, 최종 술식 폐기 불가(다른 주문 태그 덮어쓰기 효과와 중첩 가능)
- **맹독 상처**: 받는 고정 피해 10% 증가. 공격받을 시 추가로 자신 공격x20%의 고정 피해를 받음.
- **중상**: 받는 치료 효과 -50%

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Riverbank Thug | 河岸暴徒 | 河岸暴徒 | 川沿いの暴徒 | 강가의 폭도 |
