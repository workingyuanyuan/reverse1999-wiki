---
title: "혹한을 훔친 자"
description: "혹한을 훔친 자는 12TH에 등장하며 현실 피해를 주는 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "혹한을 훔친 자의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "The Stolen Winter"
  - "隆冬的盜作"
  - "隆冬的盗作"
  - "厳冬の盗作"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 등장 챕터 | [12TH 원정기](/ko/enemies/12th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 12TH-22 | 스토리 모드 | 통찰III 60레벨 | 84,600 | 1 |
| 12TH-22 | 하드 모드 | 통찰III 60레벨 | 84,600 | 2 |

## 소개

> 비웃음으로 길을 가렸던 우매한 자, 이익으로 감옥을 쌓아 올린 전쟁 포로.
>
> 마침내 올바른 답을 깨달은 그는 자신의 오만을 통렬히 비난하고, 과거의 아둔함을 저주했다. 그는 기나긴 혹한을 훔치고, 전율하는 쾌락과 언제나 척박한 대지를 부활의 어머니께 바쳤다.

## 스킬 세트 1

12TH-22 · 스토리 모드

### 패시브

**전투 판단**: 입장 시 \[전선\] 진행도 생성, 턴 시작 시 \[전선\] 진행도가 가득 차면 전투 패배.

**전략 배치**: 턴 시작 시 HP가 75%, 50%, 25%일 경우 ‘타찬카’ 1기 소환. HP가 0이 되면 2단계 진입

### 주문

**칭송 · 1단계**: 자신 음송, \[끝없는 굉음\] 상태 진입, 3턴간 지속

### 최종 술식

**굉음의 주모자**: 광역 공격, 모든 적군에게 400%의 현실 피해를 줌, \[전선\] 진행도 20% 증가, 자신에게 \[견고\] 3스택 부여

## 스킬 세트 2

12TH-22 · 하드 모드

### 패시브

**전투 판단**: 입장 시 \[전선\] 진행도 생성, 턴 시작 시 \[전선\] 진행도가 가득 차면 전투 패배.

**전략 배치**: 턴 시작 시 HP가 75%, 50%, 25%일 경우 ‘타찬카’ 1기 소환. HP가 0이 되면 2단계 진입

### 주문

**칭송 · 1단계**: 자신 음송, \[끝없는 굉음\] 상태 진입, 3턴간 지속

### 최종 술식

**굉음의 주모자**: 광역 공격, 모든 적군에게 400%의 현실 피해를 줌, \[전선\] 진행도 20% 증가, 자신에게 \[견고\] 3스택 부여

## 상태

- **전선**: 크루토프 부대의 전선 추진 진행도, 진행도가 가득 차면 전투 패배
- **끝없는 굉음**: 광역 공격, 모든 적군에게 200%의 현실 피해를 줌, 시전할 때마다 위력 증가, 3번째 시전 시 추가로 \[기절\] 부여, 1턴간 지속
- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **기절**: 행동 불가

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| The Stolen Winter | 隆冬的盗作 | 隆冬的盜作 | 厳冬の盗作 | 혹한을 훔친 자 |
