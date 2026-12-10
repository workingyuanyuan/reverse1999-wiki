---
title: "이졸데 (보스)"
description: "이졸데 (보스)는 6TH 및 무의식 영역에 등장하며 정신 피해를 주는 영혼 및 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "이졸데 (보스)의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Isolde (Boss)"
  - "伊索爾德（首領）"
  - "伊索尔德（首领）"
  - "イゾルデ（ボス）"
  - "Isolde"
  - "伊索爾德"
  - "伊索尔德"
  - "イゾルデ"
  - "이졸데"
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
| 영감 | 영혼, 천체 |
| 피해 유형 | 정신 |
| 등장 챕터 | [6TH 별은 빛나건만](/ko/enemies/6th/), [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 6TH-10 | 스토리 모드 | 영혼 | 통찰II 45레벨 | 59,622 | 1 |
| 6TH-10 | 하드 모드 | 영혼 | 통찰III 20레벨 | 67,028 | 1 |
| 51회차 EX-5 · 전투 1 | 무의식 영역 | 영혼 | 통찰III 10레벨 | 38,661 | 1 |
| 56회차 EX-7 · 전투 2 | 무의식 영역 | 천체 | 통찰III 45레벨 | 382,255 | 2 |

## 소개

> 고귀한 여배우이자, 디터스도르프 가문의 착한 딸.
>
> 저는 누구인가요... 저는 누구죠? 제발 알려주세요. 전 대체 누구죠?

## 스킬 세트 1

6TH-10 · 스토리 모드, 6TH-10 · 하드 모드, 51회차 EX-5 · 전투 1 · 무의식 영역

### 패시브

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

**커튼콜**: 공격받을 시 받는 피해 80% 감소. 다른 아군이 퇴장 시 최대 HP의 33%를 잃음

**흑기사**: 공격받은 후 다른 아군이 격앙 2스택 획득, 잃은 HP 30% 회복

### 주문

**맴도는 허밍 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 목표에게 \[연소\] 2스택 부여

**염원의 자유 · 1단계**: 광역 약화, 모든 적군의 치명타 방어 -15%, 현실 방어 -15%, 2턴간 지속

### 최종 술식

**피가 목까지 차오를 때**: 목표에게 연소 10스택 부여, 목표 이외의 다른 적군에게 연소 5스택 부여, 모든 아군에게 \[격앙\] 1스택 부여, \[간주곡\] 1회 추가 사용, 이번 공격의 마법 위력이 5%\*주 목표가 초과한 연소 스택만큼 증가

## 스킬 세트 2

56회차 EX-7 · 전투 2 · 무의식 영역

### 패시브

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

**커튼콜**: 공격받을 시 받는 피해 80% 감소. 다른 아군이 퇴장 시 최대 HP의 33%를 잃음

**흑기사**: 공격받은 후 다른 아군이 격앙 2스택 획득, 잃은 HP 30% 회복

### 주문

**맴도는 허밍 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 목표에게 \[연소\] 2스택 부여

**염원의 자유 · 1단계**: 광역 약화, 모든 적군의 치명타 방어 -15%, 현실 방어 -15%, 2턴간 지속

### 최종 술식

**피가 목까지 차오를 때**: 목표에게 연소 10스택 부여, 목표 이외의 다른 적군에게 연소 5스택 부여, 모든 아군에게 \[격앙\] 1스택 부여, \[간주곡\] 1회 추가 사용, 이번 공격의 마법 위력이 5%\*주 목표가 초과한 연소 스택만큼 증가

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.
- **연소**: 받는 치료 효과 15% 감소(효과 중첩 불가). 턴 종료 시 보유자의 공격×4%에 해당하는 고정 피해를 줌(효과 중첩 가능, 최대 30스택 중첩. 모든 연소는 \[상태 이상\] 1개로 간주. 적용 후 스택 절반 차감).
- **격앙**: 공격 시 피해 보너스 +50%(적용 후 1스택 감소)
- **간주곡**: 모든 적군에게 50%의 현실 피해를 줌, 목표가 \[연소\] 상태일 경우 \[연소\] 스택당 10%의 추가 현실 피해를 줌

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Isolde | 伊索尔德 | 伊索爾德 | イゾルデ | 이졸데 |
