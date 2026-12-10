---
title: "하인리히"
description: "하인리히는 6TH 및 무의식 영역에 등장하며 정신 피해를 주는 영혼 및 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "하인리히의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Heinrich"
  - "海因里希"
  - "ハインリヒ"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 영혼, 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [6TH 별은 빛나건만](/ko/enemies/6th/), [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 6TH-21 | 스토리 모드 | 영혼 | 통찰II 45레벨 | 30,296 | 1 |
| 6TH-21 | 하드 모드 | 영혼 | 통찰III 30레벨 | 39,991 | 1 |
| 27회차 EX-5 · 전투 2 | 무의식 영역 | 나무 | 통찰III 10레벨 | 56,943 | 2 |
| 28회차 EX-5 · 전투 2 | 무의식 영역 | 나무 | 통찰III 10레벨 | 56,943 | 2 |
| 59회차 EX-6 · 전투 1 | 무의식 영역 | 나무 | 통찰III 20레벨 | 126,943 | 2 |

## 소개

> ‘폭풍우’를 뚫고 돌아온 인물.
>
> 꿈은 그렇게 무너졌지만, 비의 장막이 땅에서 솟아오르며 두 번째 똑같은 강물이 하늘 위로 올라갔다.

## 스킬 세트 1

6TH-21 · 스토리 모드, 6TH-21 · 하드 모드

### 패시브

**조경사**: 전투 진입 및 3턴 시작 시마다 술진 \[커튼 속 풍경\] 전개

**초연**: 자연 영감 목표가 공격받을 시 받는 피해 30% 감소

### 주문

**옛꿈을 위해 · 1단계**: 단일 공격, 150%의 정신 피해를 줌. 다른 아군은 \[주문 원천\] 1스택 획득

**옛꿈을 위해 · 2단계**: 단일 공격, 225%의 정신 피해를 줌. 다른 아군은 \[주문 원천\] 1스택 획득

**내일을 위해 · 1단계**: 광역 버프, 모든 아군이 \[견고\] 1스택 획득, 다른 아군은 \[주문 원천\] 2스택 추가 획득

**내일을 위해 · 2단계**: 광역 버프, 모든 아군이 \[견고\] 2스택 획득, 다른 아군은 \[주문 원천\] 3스택 추가 획득

### 최종 술식

**분리 선언**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 명중 시 목표의 열정 -1, 목표에게 \[심란\] 상태를 추가 부여, 1턴간 지속

## 스킬 세트 2

27회차 EX-5 · 전투 2 · 무의식 영역, 28회차 EX-5 · 전투 2 · 무의식 영역, 59회차 EX-6 · 전투 1 · 무의식 영역

### 패시브

**조경사**: 전투 진입 및 3턴 시작 시마다 술진 \[커튼 속 풍경\] 전개

### 주문

**옛꿈을 위해 · 1단계**: 단일 공격, 150%의 정신 피해를 줌. 다른 아군은 \[주문 원천\] 1스택 획득

**옛꿈을 위해 · 2단계**: 단일 공격, 225%의 정신 피해를 줌. 다른 아군은 \[주문 원천\] 1스택 획득

**내일을 위해 · 1단계**: 광역 버프, 모든 아군이 \[견고\] 1스택 획득, 다른 아군은 \[주문 원천\] 2스택 추가 획득

**내일을 위해 · 2단계**: 광역 버프, 모든 아군이 \[견고\] 2스택 획득, 다른 아군은 \[주문 원천\] 3스택 추가 획득

### 최종 술식

**분리 선언**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 명중 시 목표의 열정 -1, 목표에게 \[심란\] 상태를 추가 부여, 1턴간 지속

## 상태

- **커튼 속 풍경**: 모든 아군 방어 무시율 20% 증가. 공격 후 목표에게 \[의식 혼란\] 1스택 부여
- **주문 원천**: 공격 진행 시 필요한 에너지
- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **심란**: 열정 증가 불가
- **의식 혼란**: 치명타 저항률 -25%(효과 중첩 가능, 스택당 시간 개별 계산)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Heinrich | 海因里希 | 海因里希 | ハインリヒ | 하인리히 |
