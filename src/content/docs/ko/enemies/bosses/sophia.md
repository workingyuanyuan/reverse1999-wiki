---
title: "소피아"
description: "소피아는 7TH에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "소피아의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Sophia"
  - "蘇菲亞"
  - "苏菲亚"
  - "ソフィア"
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
| 피해 유형 | 정신 |
| 등장 챕터 | [7TH 고독의 노래](/ko/enemies/7th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 7TH-20 | 스토리 모드 | 통찰III 1레벨 | 48,141 | 1 |
| 7TH-20 | 하드 모드 | 통찰III 30레벨 | 53,970 | 2 |

## 소개

> 한때는 잘못된 스승이었고, 한때는 친하고 익숙한 얼굴이었다.
>
> 당신들은 모두 선택을 했다.

## 스킬 세트 1

7TH-20 · 스토리 모드

### 패시브

**구상의 광분**: 행동 시마다 열정 1포인트 추가 획득. 열정을 잃을 시 공격×200%의 HP 회복

**석상의 가호**: 턴 시작 시 \[현실 가호\] \[정신 가호\] 중 1종 랜덤 획득. \[무리수의 승화\] 소실 시 최대 HP 50%를 잃음

**제어 적응**: 턴 종료 시 자신이 \[제어\] 상태일 경우 3턴간 \[제어 면역\] 획득

**연속 행동Ⅰ**: 행동 횟수 +1

### 주문

**진리의 밖 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×30%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[마비\] 1스택 부여

**진리의 밖 · 2단계**: 단일 공격, 120%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×40%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[마비\] 1스택 부여

**운명의 지침 · 1단계**: 광역 공격, 적군 2명에게 100%의 정신 피해를 줌. 이번 공격으로 목표에게 현재 HP 6%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[쇠약\] 1스택 부여

**운명의 지침 · 2단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 이번 공격으로 목표에게 현재 HP 8%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[쇠약\] 1스택 부여

### 최종 술식

**나아간 구체화와 밝음**: 자신 강화, \[무리수의 승화\] 상태 획득

## 스킬 세트 2

7TH-20 · 하드 모드

### 패시브

**구상의 광분**: 행동 시마다 열정 1포인트 추가 획득. 열정을 잃을 시 공격×200%의 HP 회복

**석상의 가호**: 턴 시작 시 \[현실 가호\] \[정신 가호\] 중 1종 랜덤 획득. \[무리수의 승화\] 소실 시 최대 HP 50%를 잃음

**제어 적응**: 턴 종료 시 자신이 \[제어\] 상태일 경우 3턴간 \[제어 면역\] 획득

### 주문

**진리의 밖 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×30%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[마비\] 1스택 부여

**진리의 밖 · 2단계**: 단일 공격, 120%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×40%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[마비\] 1스택 부여

**운명의 지침 · 1단계**: 광역 공격, 적군 2명에게 100%의 정신 피해를 줌. 이번 공격으로 목표에게 현재 HP 6%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[쇠약\] 1스택 부여

**운명의 지침 · 2단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 이번 공격으로 목표에게 현재 HP 8%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[쇠약\] 1스택 부여

### 최종 술식

**나아간 구체화와 밝음**: 자신 강화, \[무리수의 승화\] 상태 획득

## 상태

- **현실 가호**: 현실 피해를 받은 후 반격 진행, 정신 피해를 받은 후 해제됨
- **정신 가호**: 정신 피해를 받은 후 반격 진행, 현실 피해를 받은 후 해제됨
- **무리수의 승화**: 자신 최대 HP×50%의 피해를 막음. 행동 횟수+1, 단 열정 획득 불가, 턴 종료 시 광역 공격 1회 진행(해제 불가, 보호막과 중첩하지 않음)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 면역**: \[제어\]의 영향을 받지 않음(해제 불가)
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.
- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Sophia | 苏菲亚 | 蘇菲亞 | ソフィア | 소피아 |
