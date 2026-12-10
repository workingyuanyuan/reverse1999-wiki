---
title: "근위단 장교·톨레미"
description: "근위단 장교·톨레미는 8TH 및 각성 영역에 등장하며 현실 피해를 주는 나무 및 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "근위단 장교·톨레미의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Ptolemy, Sentinel Officer"
  - "近衛團軍官·托勒密"
  - "近卫团军官·托勒密"
  - "近衛師団士官・トレミー"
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
| 영감 | 나무, 야수 |
| 피해 유형 | 현실 |
| 등장 챕터 | [8TH 슬픈 열대](/ko/enemies/8th/), [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 8TH-18 | 스토리 모드 | 나무 | 통찰III 1레벨 | 29,357 | 1 |
| 8TH-18 | 하드 모드 | 나무 | 통찰III 30레벨 | 34,043 | 1 |
| 1회차 EX-4 · 전투 1 | 각성 영역 | 야수 | 통찰III 45레벨 | 499,872 | 2 |
| 11회차 EX-4 · 전투 1 | 각성 영역 | 나무 | 통찰III 45레벨 | 888,538 | 1 |

## 소개

> 제노의 장교, 행동이 매우 잔혹하지만 부하들을 아끼는 면모도 있다.
>
> 마도술 사고로 인해 왼쪽 눈을 잃었으나 여전히 급진적 마도학자 인종주의자이다.

## 스킬 세트 1

8TH-18 · 스토리 모드, 8TH-18 · 하드 모드, 11회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**화력 보강**: \[탄환\] 보유 공격 시 이번 공격이 반드시 치명타

**물자 봉쇄**: 첫 턴 시작 시 적군의 주문 더미에 \[폭탄 함정\] 12장 추가

### 주문

**정밀 제압 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. 적군 주문 구역의 \[폭탄 함정\] 폭발, \[폭탄 함정\] 1개마다 모든 적군이 자신 최대 HP×10%의 고정 피해를 받음

**정밀 제압 · 2단계**: 단일 공격, 250%의 현실 피해를 줌. 적군 주문 구역의 \[폭탄 함정\] 폭발, \[폭탄 함정\] 1개마다 모든 적군이 자신 최대 HP×10%의 고정 피해를 받음

**전술 휴식 · 1단계**: 자신 강화, 자신의 열정 +2 및 랜덤 탄환 2개 보충

**전술 휴식 · 2단계**: 자신 강화, 자신의 열정 +2 및 랜덤 탄환 3개 보충

### 최종 술식

**3발 점사**: 자신 음송, 1턴간 \[3점 연발\] 상태 진입

## 스킬 세트 2

1회차 EX-4 · 전투 1 · 각성 영역

### 패시브

**화력 보강**: \[탄환\] 보유 공격 시 이번 공격이 반드시 치명타

**경고의 꿈**: 턴 시작 시 각성 한계 중일 경우 나머지 아군 캐릭터의 현실 방어 +25%, 정신 방어 +25%, 2턴간 지속

### 주문

**정밀 제압 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. 적군 주문 구역의 \[폭탄 함정\] 폭발, \[폭탄 함정\] 1개마다 모든 적군이 자신 최대 HP×10%의 고정 피해를 받음

**정밀 제압 · 2단계**: 단일 공격, 250%의 현실 피해를 줌. 적군 주문 구역의 \[폭탄 함정\] 폭발, \[폭탄 함정\] 1개마다 모든 적군이 자신 최대 HP×10%의 고정 피해를 받음

**전술 휴식 · 1단계**: 자신 강화, 자신의 열정 +2 및 랜덤 탄환 2개 보충

**전술 휴식 · 2단계**: 자신 강화, 자신의 열정 +2 및 랜덤 탄환 3개 보충

### 최종 술식

**3발 점사**: 자신 음송, 1턴간 \[3점 연발\] 상태 진입

## 상태

- **폭탄 함정**: 적군에게 주문 폭발 당한 후 모든 아군이 고정 피해를 입음(사용 후 소멸, 행동 횟수 1 소모)
- **3점 연발**: 턴 시작 후 해당 음송 상태일 경우 적군 목표에게 400%의 현실 피해를 줌, 열정 +2(음송 시 행동 불가)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Ptolemy, Sentinel Officer | 近卫团军官·托勒密 | 近衛團軍官·托勒密 | 近衛師団士官・トレミー | 근위단 장교·톨레미 |
