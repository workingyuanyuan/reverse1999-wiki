---
title: "오월의 신부"
description: "오월의 신부는 무의식 영역 및 각성 영역에 등장하며 정신 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "오월의 신부의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Bride of May"
  - "五月新娘"
  - "五月の花嫁"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekWalk_2HeartResultView.lua(각성 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 암석, 천체, 야수 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 41회차 EX-6 · 전투 1 | 무의식 영역 | 암석 | 통찰III 20레벨 | 54,038 | 1 |
| 42회차 EX-6 · 전투 1 | 무의식 영역 | 천체 | 통찰III 20레벨 | 54,038 | 2 |
| 58회차 EX-5 · 전투 1 | 무의식 영역 | 암석 | 통찰III 10레벨 | 64,038 | 1 |
| 5회차 EX-3 · 전투 1 | 각성 영역 | 야수 | 통찰III 20레벨 | 351,249 | 3 |
| 18회차 EX-4 · 전투 1 | 각성 영역 | 암석 | 통찰III 45레벨 | 901,249 | 4 |

## 소개

> 숲속을 떠도는 귀신.
>
> 은반지, 부케, 맹세. 아, 그리고 흔들리는 관짝.

## 스킬 세트 1

41회차 EX-6 · 전투 1 · 무의식 영역, 58회차 EX-5 · 전투 1 · 무의식 영역

### 패시브

**원망-신부**: 처음으로 치명적인 피해를 받을 시, 자신의 \[속성 감소\] \[상태 이상\] \[제어\] 해제, 또한 해당 턴에서 \[면역\] 획득, 자신의 최대 HP 100% 회복, 열정+5, 이후 턴 시작 시마다 주문-선물하기 1회 추가 시전

**연속 행동Ⅰ**: 행동 횟수 +1

**유독**: 공격 후 목표에게 \[오염\] 1스택 부여, 2턴간 지속. 퇴장 시 모든 적군의 \[오염\] 상태 정화

### 주문

**울부짖기 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 목표가 \[상태 이상\]인 경우, 50%의 추가 정신 피해를 줌

**울부짖기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 목표가 \[상태 이상\]인 경우, 50%의 추가 정신 피해를 줌

**선물하기 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

**선물하기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

### 최종 술식

**끝없는 결혼식**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 명중 시 목표의 모든 \[상태 이상\] 1턴 연장

## 스킬 세트 2

42회차 EX-6 · 전투 1 · 무의식 영역

### 패시브

**원망-신부**: 처음으로 치명적인 피해를 받을 시, 자신의 \[속성 감소\] \[상태 이상\] \[제어\] 해제, 또한 해당 턴에서 \[면역\] 획득, 자신의 최대 HP 100% 회복, 열정+5, 이후 턴 시작 시마다 주문-선물하기 1회 추가 시전

**연속 행동Ⅰ**: 행동 횟수 +1

**유독**: 공격 후 목표에게 \[오염\] 1스택 부여, 2턴간 지속. 퇴장 시 모든 적군의 \[오염\] 상태 정화

### 주문

**울부짖기 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 목표가 \[상태 이상\]인 경우, 50%의 추가 정신 피해를 줌

**울부짖기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 목표가 \[상태 이상\]인 경우, 50%의 추가 정신 피해를 줌

**선물하기 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

**선물하기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

### 최종 술식

**끝없는 결혼식**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 명중 시 목표의 모든 \[상태 이상\] 1턴 연장

## 스킬 세트 3

5회차 EX-3 · 전투 1 · 각성 영역

### 패시브

**연속 행동Ⅰ**: 행동 횟수 +1

**치유의 꿈**: 턴 종료 시 다른 아군이 잃은 HP 20% 회복

**신혼 서약**: 필드에 아군이 생존해 있을 시 자신이 받는 피해 50% 감소

**유독**: 공격 후 목표에게 \[오염\] 1스택 부여, 1턴간 지속. 퇴장 시 모든 적군의 \[오염\] 상태 정화

### 주문

**울부짖기 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 목표가 \[상태 이상\]인 경우, 50%의 추가 정신 피해를 줌

**울부짖기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 목표가 \[상태 이상\]인 경우, 50%의 추가 정신 피해를 줌

**선물하기 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

**선물하기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

### 최종 술식

**끝없는 결혼식**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 명중 시 목표의 모든 \[상태 이상\] 1턴 연장

## 스킬 세트 4

18회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**원망-신부**: 처음으로 치명적인 피해를 받을 시, 자신의 \[속성 감소\] \[상태 이상\] \[제어\] 해제, 또한 해당 턴에서 \[면역\] 획득, 자신의 최대 HP 100% 회복, 열정+5, 이후 턴 시작 시마다 주문-선물하기 1회 추가 시전

**신혼 서약**: 필드에 아군이 생존해 있을 시 자신이 받는 피해 50% 감소

### 주문

**울부짖기 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 목표가 \[상태 이상\]인 경우, 50%의 추가 정신 피해를 줌

**울부짖기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 목표가 \[상태 이상\]인 경우, 50%의 추가 정신 피해를 줌

**선물하기 · 1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

**선물하기 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

### 최종 술식

**끝없는 결혼식**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 명중 시 목표의 모든 \[상태 이상\] 1턴 연장

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **면역**: \[속성 감소\] \[상태 이상\] \[제어\]의 영향을 받지 않음.
- **오염**: 행동 후 사용자 공격×20%의 고정 피해를 받음(중첩 가능)
- **불안**: 받는 정신 피해 25% 증가(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Bride of May | 五月新娘 | 五月新娘 | 五月の花嫁 | 오월의 신부 |
