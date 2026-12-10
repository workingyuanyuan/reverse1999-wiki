---
title: "장군 부관·몰디르"
description: "장군 부관·몰디르는 8TH에 등장하며 현실 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Moldir, Admiral's Aide"
  - "將軍副官·莫莉德爾"
  - "将军副官·莫莉德尔"
  - "元帥の副官・モルダー"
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
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [8TH 슬픈 열대](/ko/enemies/8th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 8TH-21 | 스토리 모드 | 통찰III 1레벨 | 15,705 |
| 8TH-21 | 하드 모드 | 통찰III 30레벨 | 27,680 |

## 소개

> 제노의 군인, 이고르 장군의 부관이자 양녀.
>
> 내성적이고 무뚝뚝하지만 명령 수행에 주저함이 없다. 능력이 뛰어나 많은 중책을 맡고 있다. 로페라에게는 다정하고 온화한 언니로 보인다.

## 스킬

### 패시브

**공격 리듬**: 공격 후 \[총력\] 1스택 획득, \[재생\] 1스택 잃음. 피격 후 \[재생\] 1스택 획득, \[총력\] 1스택 잃음

### 주문

**군용 체술 · 1단계**: 단일 공격, 150%의 현실 피해를 줌, 치명타 후 해당 공격 1회 추가

**반격 자세 · 1단계**: 자신 카운터, 1턴간 \[반격 자세\] 진입, 공격받은 후 공격자에게 반격, 150%의 현실 피해를 줌, 반격 후 1턴간 목표 \[무장 해제\]

### 최종 술식

**기세를 타는 법**: 자신 강화, 자신의 치명타율 100% 증가, 3턴간 지속

## 상태

- **총력**: 주는 피해 5% 증가(중첩 가능, 최대 50스택 중첩, 해제 불가).
- **재생**: 턴 시작 시마다, 자신 최대 HP의 1% 회복(중첩 가능, 최대 50스택 중첩, 해제 불가).
- **반격 자세**: 공격받은 후 공격자에게 반격, 150%의 현실 피해를 줌, 반격 후 1턴간 목표 \[무장 해제\]
- **무장 해제**: 공격 유형 일반 주문 사용 불가.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Moldir, Admiral's Aide | 将军副官·莫莉德尔 | 將軍副官·莫莉德爾 | 元帥の副官・モルダー | 장군 부관·몰디르 |
