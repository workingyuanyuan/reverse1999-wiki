---
title: "한계 초월의 죄수"
description: "한계 초월의 죄수는 갈기의 게시판에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Captive of Transcendentality"
  - "超限的囚徒"
  - "超越の囚人"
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
  - title: "Reverse: 1999 Wiki (Fandom), Captive of Transcendentality (Enemy), 판 87123"
    url: https://reverse1999.fandom.com/wiki/Captive_of_Transcendentality_(Enemy)?oldid=87123
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 등장 챕터 | [갈기의 게시판](/ko/enemies/manes-bulletin/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 한계 초월의 죄수 | 갈기의 게시판 | 통찰III 60레벨 | 100,000,000 |

## 소개

> 비현실적인 존재. 문자와 문자 사이, 눈에 띄지 않는 벽 모퉁이의 틈새, 거울 뒷면, 먼지 한 톨, 그리고 말라버린 장미 꽃잎에 존재한다.
>
> "그것에는 아무런 의미가 없다. 그렇다. 우리는 늘 무의미에서 의미를 찾으려 한다. 무한이라 불러도 될 만큼 길고, 찰나라 부를 수 있을 정도로 짧은 삶을 채우기 위해."

## 스킬

### 패시브

**문학적 교류**: 피격 후 은닉도 -2(턴마다 최대 5회 발동). 상성 공격을 받을 시 은닉도 -3(턴마다 최대 2회 발동). 제어 상태 면역, 대신 은닉도 -10. 의식 주문을 제외한 직접 시전 대상이 될 시 은닉도 -5. 자신의 은닉도가 사라지면 상대방이 \[목격 턴\]과 추가 점수 획득(추가 점수 최대 4회). \[목격 턴\] 종료 후 은닉도 회복

**질문의 답**: 피격 시 공격 측 마법 위력 -30%, 단일 추가 행동 공격을 받을 시 공격 측 최종 술식 위력 +30%. 턴 종료 시 \[목격 턴\]이 아닐 시 모든 적에게 \[대답\] 상태 3스택 부여. 광역/단일 공격을 받을 시 공격자의 \[대답\] 1/2스택 제거

**다중 자문의 한계**: 턴 종료 시 \[목격 턴\]이 아니라면 자신에게 \[예의\] 5스택 부여. 자신의 능력이 1회/2회 상승할 시 10/20스택 획득으로 변경. 단일 최종 술식 공격을 받을 시 \[예의\] 5스택 감소

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 상성이 아닌 공격을 받을 시 치명타 방어 100% 증가. 한 번에 받는 피해가 HP 30칸을 넘지 않는다. 잃은 HP가 20/40/100칸일 시 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 증가, 최종 피해 0%/40%/60% 증가. 이후 잃은 HP 100칸당 최종 피해 감소 5% 증가, 최종 피해 10% 증가(최대 6회 중첩) 잃은 HP가 40/100칸일 시 자신이 받는 효과 상승 1회/2회

**재구성**: 턴 시작 시 \[목격 턴\]이 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 및 이후 자신이 \[재구성·위력\] 2스택 획득

### 주문

**이념의 균열 · 1단계**: 광역 공격, 2명의 적에게 250%의 정신 피해를 줌. 또한 대상에게 \[세뇌\] 1스택 부여, 2턴간 지속. 자신의 능력이 최소 1회 상승할 시 100%의 정신 피해를 줌

**존재의 소실 · 1단계**: 광역 공격, 2명의 적에게 250%의 정신 피해를 줌. 또한 대상에게 잃은 HP 20%의 고정 피해를 줌. 자신의 능력이 최소 1회 상승할 시 100%의 정신 피해를 줌

### 최종 술식

**무한 순환의 답**: 광역 공격, 모든 적에게 250%의 정신 피해를 줌. 또한 대상에게 \[사변\] 상태 부여, 1턴간 지속. 자신의 능력이 2회 상승할 시 100%의 정신 피해를 줌

## 상태

- **목격 턴**: 목격 턴에서 적은 공격 시전 불가. 목격 턴 진입 시 전투 턴 한도도 따라서 증가
- **대답**: 마법 위력 -5%, 최종 술식 위력 -5%(중첩 가능, 최대 20스택 중첩)
- **예의**: 술식 위력 3% 증가(효과 중첩 가능, 최대 100스택 중첩, 해제 불가, 최종 술식 시전 후 소멸).
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **세뇌**: 최대 HP -20%(4스택 중첩 가능, 턴 개별 결산)
- **사변**: 피해 보너스 -200%, 주문 직접 사용 후 열정 +1

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Captive of Transcendentality | 超限的囚徒 | 超限的囚徒 | 超越の囚人 | 한계 초월의 죄수 |
