---
title: "꿈속의 왕(모체)"
description: "꿈속의 왕(모체)는 4TH에 등장하며 현실 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Lord of Dream (Matrix)"
  - "夢境之主(母體)"
  - "梦境之主(母体)"
  - "夢境のヌシ（母体）"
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
| 영감 | 영혼 |
| 피해 유형 | 현실 |
| 등장 챕터 | [4TH 호랑이들의 황금](/ko/enemies/4th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 4TH-21 | 스토리 모드 | 통찰II 20레벨 | 20,971 |
| 4TH-21 | 하드 모드 | 통찰II 45레벨 | 32,773 |

## 소개

> 가상 몽유 치료 기계가 만들어 낸 꿈에서 나타난 환상,
>
> 조물주를 모방하여 만든 피조물, 형체가 조금 흐릿하다. 그것은 깨어나지 않을 것이며, 이곳의 의지도 마찬가지이다.

## 스킬

### 패시브

**인장 시전**: 턴 시작 시 악감정 8스택을 보유한 경우, 악감정을 소모해 최종 술식 \[솟아나는 악감정\] 시전. 유감 8스택을 보유한 경우, 유감을 소모해 최종 술식 \[찢어진 유감\] 시전.

**멸망의 후렴**: 턴 종료 시 다른 아군이 존재하지 않는 경우, 피해가 절반 줄어든 최종 술식 \[솟아나는 악감정\] \[찢어진 유감\] 시전.

**영원한 대가**: 다른 개체가 남은 채 치명적인 피해를 받을 시, 즉시 다른 부위를 파괴하고 최대 HP의100% 회복(최대 1회 발동)

### 최종 술식

**솟아나는 악감정**: 단일 공격, 가장 HP가 높은 적군에게 500%의 현실 피해를 줌. 명중 시 대상에게 \[악의\] 1스택 부여.

**찢어진 유감**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. 명중 시 대상에게 \[망념\] 1스택 부여.

## 상태

- **솟아나는 악감정**: 강력 단일 공격 1회 시전.
- **찢어진 유감**: 강력 광역 공격 1회 시전.
- **악의**: 피해 감면 -5%, 최대 5스택 중첩.
- **망념**: 피해 보너스 -5%, 최대 5스택 중첩.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Lord of Dream (Matrix) | 梦境之主(母体) | 夢境之主(母體) | 夢境のヌシ（母体） | 꿈속의 왕(모체) |
