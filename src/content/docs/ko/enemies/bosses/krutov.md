---
title: "크루토프"
description: "크루토프는 12TH에 등장하며 현실 피해를 주는 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Krutov"
  - "格魯托夫"
  - "格鲁托夫"
  - "フロートホフ"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
  - title: "Reverse: 1999 Wiki (Fandom), Krutov (Enemy), 판 108087"
    url: https://reverse1999.fandom.com/wiki/Krutov_(Enemy)?oldid=108087
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 등장 챕터 | [12TH 원정기](/ko/enemies/12th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 12TH-21 | 스토리 모드 | 통찰III 60레벨 | 58,725 |
| 12TH-21 | 하드 모드 | 통찰III 60레벨 | 58,725 |

## 소개

> 야심만만한 그리폰 군단의 전 참모장. 재건의 손과 동맹을 맺었다.
>
> 정복을 위해, 약탈을 위해, 그는 한 치의 망설임도 없이 의지를 관철할 것이다. 수많은 생명의 맥을 찢어놓을 때까지.

## 스킬

### 패시브

**방공 대피**: \[공중 증원\] 및 2단계 이상의 주문 공격을 받을 시, 자신의 모든 음송 상태 해제. 3번째 턴 시작 시 강화된 최종 술식을 1회 시전하고 전투 종료, 그전까지 처치 불가

### 주문

**야심 약탈 · 1단계**: 자신 음송, \[끝없는 굉음\] 상태 진입, 3턴간 지속

**정복의 의지 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 목표에게 \[열상Ⅰ\] 부여, 2턴간 지속

**정복의 의지 · 2단계**: 단일 공격, 250%의 현실 피해를 줌, 목표에게 \[열상Ⅰ\] 부여, 2턴간 지속

### 최종 술식

**생명 경시**: 광역 공격, 모든 적군에게 400%의 현실 피해를 주고, 랜덤 목표 2기를 전방으로 2칸 이동시킴

## 상태

- **공중 증원**: 모든 적군에게 최대 HP의 일정 비율만큼 고정 피해를 줌, 모든 \[음송\] 상태 해제
- **끝없는 굉음**: 광역 공격, 모든 적군에게 200%의 현실 피해를 줌, 시전할 때마다 위력 증가, 3번째 시전 시 추가로 \[기절\] 부여, 1턴간 지속
- **열상Ⅰ**: 공격받을 시 추가로 사용자 공격×20%의 고정 피해를 받음
- **기절**: 행동 불가

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Krutov | 格鲁托夫 | 格魯托夫 | フロートホフ | 크루토프 |
