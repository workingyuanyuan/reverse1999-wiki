---
title: "탈피의 잔향"
description: "탈피의 잔향은 갈기의 게시판에 등장하며 정신 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "The Cocooned Lament"
  - "蛻化的殘響"
  - "蜕化的残响"
  - "羽化の残響"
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
| 영감 | 나무 |
| 피해 유형 | 정신 |
| 등장 챕터 | [갈기의 게시판](/ko/enemies/manes-bulletin/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 탈피의 잔향 | 갈기의 게시판 | 통찰III 60레벨 | 100,000,000 |

## 소개

> 비현실적인 존재. 터지기 전에는 누구나 그 안에서 무엇이 나올지 기대하는 아름다운 고치.
>
> 새로 태어난, 화려한 무늬를 지닌, 날개를 살며시 떠는 나방일까?

## 스킬

### 패시브

**정체**: 피격 후 은닉도 -2(턴마다 최대 5회 발동). 상성 공격을 받을 시 은닉도 -3(턴마다 최대 2회 발동). 제어 상태 면역, 대신 은닉도 -10. 추가 행동 공격을 받을 시 은닉도 -3(턴마다 최대 6회 발동). 자신의 은닉도가 사라지면 상대방이 \[목격 턴\]과 추가 점수 획득(추가 점수 최대 4회). \[목격 턴\] 종료 후 은닉도 회복

**고치옷**: 추가 행동이 아닌 공격을 받을 시 치명타 저항률+50%, 치명타 방어+50%. 최종 술식 시전 후 이전 아군을 제거하고 새 아군 소환

**탈바꿈**: 아군 행동 후 자신이 \[고치 파괴\] 1스택 획득. 자신의 능력이 1회/2회 상승할 시 2/3스택 획득으로 변경. 최종 술식 시전 후 자신의 \[고치 파괴\] 상태 제거

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 상성이 아닌 공격을 받을 시 치명타 방어 100% 증가. 한 번에 받는 피해가 HP 30칸을 넘지 않는다. 잃은 HP가 20/40/100칸일 시 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 증가, 최종 피해 0%/40%/60% 증가. 이후 잃은 HP 100칸당 최종 피해 감소 5% 증가, 최종 피해 10% 증가(최대 6회 중첩) 잃은 HP가 40/100칸일 시 자신이 받는 효과 상승 1회/2회

**재구성**: 턴 시작 시 \[목격 턴\]이 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 및 이후 자신이 \[재구성·위력\] 2스택 획득

### 주문

**미혹 · 1단계**: 단일 공격, 120%의 정신 피해를 줌. 목표가 \[혼란\] 상태일 경우 추가로 100%의 정신 피해를 줌. 또한 대상에게 \[무장 해제\] 상태 2턴 부여. 자신의 능력이 최소 1회 상승할 시 80%의 정신 피해를 줌

**착란 · 1단계**: 광역 공격, 2명의 적에게 300%의 정신 피해를 줌. 또한 대상에게 \[혼란\] 상태 부여, 2턴간 지속. 자신의 능력이 최소 1회 상승할 시 80%의 추가 정신 피해를 줌

### 최종 술식

**인분의 파도 속 미아**: 광역 공격, 모든 적에게 240%의 정신 피해를 주고 대상에게 \[혼란\] 부여, 2턴간 지속. 또한 랜덤 목표에게 주문1 공격 1회 시전. 자신의 능력이 2회 상승할 시 80%의 정신 피해를 줌

## 상태

- **목격 턴**: 목격 턴에서 적은 공격 시전 불가. 목격 턴 진입 시 전투 턴 한도도 따라서 증가
- **고치 파괴**: 피해 보너스, 피해 감면 +2.5%(해제 불가, 중첩 가능)
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **혼란**: 3스택 중첩 시 2턴간 \[피해 보너스 감소I\] 상태 부여.
- **무장 해제**: 공격 유형 일반 주문 사용 불가.
- **피해 보너스 감소I**: 피해 보너스 -40%

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| The Cocooned Lament | 蜕化的残响 | 蛻化的殘響 | 羽化の残響 | 탈피의 잔향 |
