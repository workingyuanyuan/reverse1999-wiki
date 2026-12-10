---
title: "고치 속 존재"
description: "고치 속 존재는 무의식 영역에 등장하며 정신 피해를 주는 야수 및 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "고치 속 존재의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Cocooned Being"
  - "繭中物"
  - "茧中物"
  - "繭の中のもの"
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
| 영감 | 야수, 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 43회차 EX-7 · 전투 1 | 무의식 영역 | 야수 | 통찰III 45레벨 | 154,210 | 1 |
| 43회차 EX-7 · 전투 1 | 무의식 영역 | 야수 | 통찰III 45레벨 | 154,210 | 2 |
| 50회차 EX-7 · 전투 2 | 무의식 영역 | 야수 | 통찰III 45레벨 | 224,210 | 1 |
| 50회차 EX-7 · 전투 2 | 무의식 영역 | 야수 | 통찰III 45레벨 | 224,210 | 2 |
| 62회차 EX-7 · 전투 2 | 무의식 영역 | 나무 | 통찰III 45레벨 | 334,210 | — |

## 소개

> 어두운 바닷바람 속에 응축된 한 개의 고치
>
> 약하고 여린 태막은 검은색과 푸른색으로 수놓인 비단 천을 두르고 있다. 고치 속에서 꿈틀거리는 것은 태양을 위험한 암초에 부딪히게 만든다. 모든 것은 마치 햇빛이 사라지는 것처럼 사라진다. 그녀는 태양의 채층 옆에서 우화한다.

## 스킬 세트 1

43회차 EX-7 · 전투 1 · 무의식 영역, 50회차 EX-7 · 전투 2 · 무의식 영역

### 패시브

**번데기 방**: 전투 진입 및 턴 시작 시 아군 필드 위 또는 후열에 존재하는 아군 1명마다, 자신의 피해 감면 5% 증가, 1턴 지속(최대 5스택 중첩)

**비늘과 날개의 서열Ⅰ**: 2단계 진입 후 턴 종료 시마다 자신이 \[탈피\] 상태가 아닐 경우 재건의 손 멤버 2명을 아군 후열로 랜덤 소환, 임의의 아군 사망 후 \[탈피\] 음송 상태 1턴 연장

### 주문

**튀어 오름 · 1단계**: 광역 공격, 적군 2명에게 100%의 정신 피해를 주고 자신 공격×50%의 고정 피해를 추가로 줌

**튀어 오름 · 2단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 주고 자신 공격×50%의 고정 피해를 추가로 줌

**북의 유혹 · 1단계**: 광역 강화, 모든 아군이 받는 피해 15% 감소, 2턴 지속. 필드에 임의의 아군이 존재하지 않을 경우 누쿠타이오 사람 1명 소환. 필드에 임의의 아군이 존재할 경우 아군 후열로 소환

**북의 유혹 · 2단계**: 광역 강화, 모든 아군이 받는 피해 20% 감소, 2턴 지속. 필드에 임의의 아군이 존재하지 않을 경우 누쿠타이오 사람 1명 소환. 필드에 임의의 아군이 존재할 경우 아군 후열로 소환

### 최종 술식

**고치의 틈새에서**: 광역 공격, 적군 2명에게 300%의 정신 피해를 줌. 명중 시 목표에게 \[혼란\] 상태 부여, 1턴간 지속

## 스킬 세트 2

43회차 EX-7 · 전투 1 · 무의식 영역, 50회차 EX-7 · 전투 2 · 무의식 영역

### 패시브

**번데기 방**: 전투 진입 및 턴 시작 시 아군 필드 위 또는 후열에 존재하는 아군 1명마다, 자신의 피해 감면 5% 증가, 1턴 지속(최대 5스택 중첩)

**비늘과 날개의 서열Ⅰ**: 2단계 진입 후 턴 종료 시마다 자신이 \[탈피\] 상태가 아닌 경우 재건의 손 멤버 2명을 아군 후방에 소환. 임의의 아군 사망 후 \[탈피\] 음송 상태 지속 턴 +1

### 주문

**분출 · 1단계**: 단일 공격, 적군 4번 캐릭터에게 200%의 정신 피해를 줌, 목표가 \[혼란\] 보유 시 목표 최대 HP×10%의 고정 피해를 추가로 줌

**분출 · 2단계**: 단일 공격, 적군 4번 캐릭터에게 250%의 정신 피해를 줌, 목표가 \[혼란\] 보유 시 목표 최대 HP×10%의 고정 피해를 추가로 줌

**벗어던짐 · 1단계**: 광역 공격, 적군 2명에게 150%의 정신 피해를 줌, 자신이 \[탈피\] 상태가 아닐 경우 열정 +1

**벗어던짐 · 2단계**: 광역 공격, 적군 2명에게 200%의 정신 피해를 줌, 자신이 \[탈피\] 상태가 아닐 경우 열정 +1

### 최종 술식

**바닷바람의 장례Ⅰ**: 자신 음송, 자신이 \[탈피\]의 음송 상태일 경우 \[탈피\] 상태 종료, \[소박한 어둠에서의 시작\] 즉시 시전, 이후 자신 \[탈피\] 상태 다시 진입, 3턴간 지속

자신이 \[탈피\]의 음송 상태가 아닐 경우 자신 \[탈피\] 상태 진입, 1턴간 지속

## 상태

- **탈피**: 음송 3턴, 종료 후 모든 적군에게 \[소박한 어둠에서의 시작\] 시전
- **혼란**: 3스택 중첩 시 2턴간 \[피해 보너스 감소I\] 상태 부여.
- **소박한 어둠에서의 시작**: 광역 공격, 필드 위 모든 아군이 현재 HP의 50%를 잃음, 모든 적군에게 300%의 정신 피해를 주고 적군 3, 4번 캐릭터에게 2턴 동안 \[혼란\] 상태 부여

  필드에 다른 아군이 없을 경우 적군 1, 2번 캐릭터에게 2턴 동안 \[혼란\] 상태 추가 부여
- **피해 보너스 감소I**: 피해 보너스 -40%

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Cocooned Being | 茧中物 | 繭中物 | 繭の中のもの | 고치 속 존재 |
