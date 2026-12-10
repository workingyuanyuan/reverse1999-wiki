---
title: "오페라의 유령·탄식"
description: "오페라의 유령·탄식은 6TH에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "오페라의 유령·탄식의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Singing Phantom - Mezzo"
  - "歌靈魅影·抒歎調"
  - "歌灵魅影·抒叹调"
  - "オペラ座の霊・高唱"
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
| 등장 챕터 | [6TH 별은 빛나건만](/ko/enemies/6th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 6TH-24 | 스토리 모드 | 통찰III 1레벨 | 53,932 | 1 |
| 6TH-24 | 하드 모드 | 통찰III 30레벨 | 60,716 | 2 |

## 소개

> 히스테릭한 그 사람이 불러낸, 슬픔에 탄식하는 영혼.
>
> 공연의 끝이 다가오면 애절함, 슬픔, 방황, 환멸이 그 위로 흐르고 그 모든 것에 그녀가 작게 탄식한다.

## 스킬 세트 1

6TH-24 · 스토리 모드

### 패시브

**제어 면역**: \[제어\]의 영향을 받지 않음.

**연속 행동Ⅰ**: 행동 횟수 +1

**증오의 불**: 공격받은 후 자신과 공격자가 \[연소\] 3스택 획득. 해당 주문이 2/3단계인 경우, 자신은 \[연소\] 5스택 추가 획득

**영혼의 잔재**: 공격받을 시 받는 피해 50% 감소. 턴 시작 시 자신의 \[연소\]가 30스택 달성 시, 2턴간 \[잔재\] 상태 부여, 동시에 아군 술진 및 모든 적군의 \[상태 이상\] 해제

**어둠의 노래**: 전투 진입 및 이후 4턴 시작 시마다 술진 \[어둠의 종막\] 설치. 턴 종료 시 광역 공격 1회. 모든 적군에게 150%의 현실 피해를 줌, 공격 후 공격이 가장 높은 적군에게 \[흑염\] 2스택 부여

### 주문

**아름다운 강림 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 공격 후 목표에게 \[흑염\] 2스택 부여

**일장춘몽 · 1단계**: 광역 공격, 적군 2명에게 100%의 현실 피해를 줌. 공격 후 목표에게 \[흑염\] 1스택 부여

### 최종 술식

**꽃의 몰락**: 광역 공격, 모든 적군에게 200%의 현실 피해를 줌. 공격 후 목표에게 \[흑염\] 3스택 부여

## 스킬 세트 2

6TH-24 · 하드 모드

### 패시브

**제어 면역**: \[제어\]의 영향을 받지 않음.

**연속 행동Ⅰ**: 행동 횟수 +1

**증오의 불**: 공격받은 후 자신과 공격자가 \[연소\] 3스택 획득. 해당 주문이 2/3단계인 경우, 자신은 \[연소\] 5스택 추가 획득

**영혼의 잔재**: 공격받을 시 받는 피해 50% 감소. 턴 시작 시 자신의 \[연소\]가 30스택 달성 시, 2턴간 \[잔재\] 상태 부여, 동시에 아군 술진 및 모든 적군의 \[상태 이상\] 해제

**어둠의 노래**: 전투 진입 및 이후 4턴 시작 시마다 술진 \[어둠의 종막\] 전개. 턴 종료 시 광역 공격 1회. 모든 적군에게 150%의 현실 피해를 줌. 공격 후 공격이 가장 높은 적군에게 \[흑염\] 2스택 부여

### 주문

**아름다운 강림 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. 공격 후 목표에게 \[흑염\] 2스택 부여

**일장춘몽 · 1단계**: 광역 공격, 적군 2명에게 100%의 현실 피해를 줌. 공격 후 목표에게 \[흑염\] 1스택 부여

### 최종 술식

**꽃의 몰락**: 광역 공격, 모든 적군에게 200%의 현실 피해를 줌. 공격 후 목표에게 \[흑염\] 3스택 부여

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **연소**: 받는 치료 효과 15% 감소(효과 중첩 불가). 턴 종료 시 보유자의 공격×4%에 해당하는 고정 피해를 줌(효과 중첩 가능, 최대 30스택 중첩. 모든 연소는 \[상태 이상\] 1개로 간주. 적용 후 스택 절반 차감).
- **잔재**: 행동 불가, 받는 피해 100% 증가, \[연소\]를 획득할 수 없음. 턴 종료 시 자신 공격\*120%의 고정 피해를 받음
- **어둠의 종막**: 적군 캐릭터가 턴 시작 시 \[흑염\] 2스택 획득, 아군이 턴 시작 시 빙의 영혼 소환(빙의 영혼은 동시에 최대 2개까지 존재)
- **흑염**: 공격 3% 감소, 현실 방어/정신 방어 6% 감소, 턴 종료 시 \[연소\] 1스택 획득(중첩 가능)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Singing Phantom - Mezzo | 歌灵魅影·抒叹调 | 歌靈魅影·抒歎調 | オペラ座の霊・高唱 | 오페라의 유령·탄식 |
