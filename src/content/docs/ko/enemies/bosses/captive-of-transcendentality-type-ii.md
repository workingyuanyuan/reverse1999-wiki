---
title: "한계 초월의 죄수·Ⅱ형"
description: "한계 초월의 죄수·Ⅱ형은 갈기의 게시판에 등장하며 정신 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "한계 초월의 죄수·Ⅱ형의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Captive of Transcendentality Type II"
  - "超限的囚徒·Ⅱ型"
  - "超越の囚人・Ⅱ型"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: BossRushController.lua(갈기의 게시판)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/bossrush/controller/BossRushController.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: Activity128Config.lua(갈기의 게시판)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/versionactivity1_4/act128/config/Activity128Config.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | — |
| 피해 유형 | 정신 |
| 등장 챕터 | [갈기의 게시판](/ko/enemies/manes-bulletin/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 한계 초월의 죄수·Ⅱ형 | 갈기의 게시판 | 통찰III 60레벨 | 200,000,000 | 1 |
| 한계 초월의 죄수·Ⅱ형 | 갈기의 게시판 이벤트 모드 | 통찰III 60레벨 | 200,000,000 | 2 |

## 소개

> 비현실적인 존재. 문자와 문자 사이, 눈에 띄지 않는 벽 모퉁이의 틈새, 거울 뒷면, 먼지 한 톨, 그리고 말라버린 장미 꽃잎에 존재한다.
>
> "그것에는 아무런 의미가 없다. 그렇다. 우리는 늘 무의미에서 의미를 찾으려 한다. 무한이라 불러도 될 만큼 길고, 찰나라 부를 수 있을 정도로 짧은 삶을 채우기 위해."

## 스킬 세트 1

한계 초월의 죄수·Ⅱ형 · 갈기의 게시판

### 패시브

**대답 없는 질문**: 턴 종료 후 적군이 \[대답\] 3스택 획득. 광역/단일 공격을 받은 후 공격자의 \[대답\] 1/2스택 제거

**의식 간섭**: 적군이 공격을 받을 시 해당 공격으로 최대 HP의 25%를 잃을 때마다 \[마비\] \[세뇌\] 1스택 획득

**다중 자문의 족쇄**: 턴 종료 시 \[예의\] 5스택 획득. 자신의 능력이 1/2회 증가 시 추가로 \[예의\] 5/10스택 획득. 단일 최종 술식 공격을 받은 후 \[예의\] 5스택을 잃음

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**제어 면역**: \[제어\]의 영향을 받지 않음.

**행복**: 단일 피해로 받는 피해가 HP 60단계를 초과하지 않음. HP를 20/40/100단계 잃었을 경우, 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 획득, 최종 피해 증가 0%/40%/60% 획득. 이후 HP를 100단계 잃을 때마다 최종 피해 감소 5%, 최종 피해 증가 10% 획득(최대 6회 획득). HP를 40/100단계 잃었을 경우, 자신의 효과 1회/2회 증가

**재구성**: 턴 시작 시 인내력 파괴 상태가 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 이후 자신이 추가로 \[재구성·위력\] 2스택 획득

### 주문

**꿈의 경계 · 1단계**: 단일 공격, 1명의 적에게 300%의 정신 피해를 주고 대상에게 \[세뇌\] 1스택 부여, 2턴간 지속. 자신의 능력이 1/2회 상승할 시 추가로 100%/200%의 정신 피해를 줌

**현실의 허망 · 1단계**: 단일 공격, 1명의 적에게 300%의 정신 피해를 주고 대상에게 추가로 \[마비\] 1스택 부여. 자신의 능력이 1/2회 상승할 시 추가로 \[마비\] 1/2스택 부여

### 최종 술식

**자기지시의 역설**: 단일 공격, 1명의 적에게 400%의 정신 피해를 주고 대상에게 \[사변\] 상태 부여, 1턴간 지속. 자신의 능력이 2회 상승할 시 추가로 100%의 정신 피해를 줌

## 스킬 세트 2

한계 초월의 죄수·Ⅱ형 · 갈기의 게시판 이벤트 모드

### 패시브

**대답 없는 질문**: 턴 종료 후 적군이 \[대답\] 3스택 획득. 광역/단일 공격을 받은 후 공격자의 \[대답\] 1/2스택 제거

**의식 간섭**: 적군이 공격을 받을 시 해당 공격으로 최대 HP의 25%를 잃을 때마다 \[마비\] \[세뇌\] 1스택 획득

**다중 자문의 족쇄**: 턴 종료 시 \[예의\] 5스택 획득. 자신의 능력이 1/2회 증가 시 추가로 \[예의\] 5/10스택 획득. 단일 최종 술식 공격을 받은 후 \[예의\] 5스택을 잃음

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**제어 면역**: \[제어\]의 영향을 받지 않음.

**행복**: 단일 피해로 받는 피해가 HP 60단계를 초과하지 않음. HP를 30/60/120단계 잃은 경우 받는 고정 피해 30%/60%/96% 감소, 최종 피해 면역 20%/40%/60% 획득, 최종 피해 증가 0%/40%/60% 획득. 이후 HP를 80단계 잃을 때마다 최종 피해 감소 5%, 최종 피해 증가 10% 획득(최대 7회 획득). HP를 40/100단계 잃은 경우 자신의 효과 획득 1회/2회 증가

**재구성**: 턴 시작 시 인내력 파괴 상태가 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 이후 자신이 추가로 \[재구성·위력\] 2스택 획득

### 주문

**꿈의 경계 · 1단계**: 단일 공격, 1명의 적에게 300%의 정신 피해를 주고 대상에게 \[세뇌\] 1스택 부여, 2턴간 지속. 자신의 능력이 1/2회 상승할 시 추가로 100%/200%의 정신 피해를 줌

**현실의 허망 · 1단계**: 단일 공격, 1명의 적에게 300%의 정신 피해를 주고 대상에게 추가로 \[마비\] 1스택 부여. 자신의 능력이 1/2회 상승할 시 추가로 \[마비\] 1/2스택 부여

### 최종 술식

**자기지시의 역설**: 단일 공격, 1명의 적에게 400%의 정신 피해를 주고 대상에게 \[사변\] 상태 부여, 1턴간 지속. 자신의 능력이 2회 상승할 시 추가로 100%의 정신 피해를 줌

## 상태

- **대답**: 마법 위력 -5%, 최종 술식 위력 -5%(중첩 가능, 최대 20스택 중첩)
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.
- **세뇌**: 최대 HP -20%(4스택 중첩 가능, 턴 개별 결산)
- **예의**: 술식 위력 3% 증가(효과 중첩 가능, 최대 100스택 중첩, 해제 불가, 최종 술식 시전 후 소멸).
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **사변**: 피해 보너스 -200%, 주문 직접 사용 후 열정 +1

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality Type II | 超限的囚徒·Ⅱ型 | 超限的囚徒·Ⅱ型 | 超越の囚人・Ⅱ型 | 한계 초월의 죄수·Ⅱ형 |
