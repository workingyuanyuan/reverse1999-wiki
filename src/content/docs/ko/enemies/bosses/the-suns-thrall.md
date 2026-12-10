---
title: "태양의 충신"
description: "태양의 충신은 갈기의 게시판에 등장하며 정신 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "The Sun's Thrall"
  - "太陽的寵臣"
  - "太阳的宠臣"
  - "太陽の寵臣"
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
| 영감 | 암석 |
| 피해 유형 | 정신 |
| 등장 챕터 | [갈기의 게시판](/ko/enemies/manes-bulletin/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 태양의 충신 | 갈기의 게시판 | 통찰III 60레벨 | 100,000,000 |

## 소개

> 비현실적인 존재. 거대한 몸집을 가지고, 다양한 이상 현상을 동반하며 결코 연주를 멈추지 않는다. 사람들은 양손을 들어 태양왕과 벨 에포크 시대의 찬란함이 현재를 뒤덮는 것을 환영하고, 나팔 소리 속에서 그 빛은 마침내 반영에 녹아든다.
>
> 우리는 도시가 하늘에서 떨어지고, 비가 하늘로 솟구치는 시대에 살고 있다. 다음에는 또 어떤 이상한 일이 일어날까?

## 스킬

### 패시브

**빛바래지 않은**: 공격받은 후 은닉도 -2(턴마다 최대 5회 발동). 상성 공격을 받은 후 은닉도 -3(턴마다 최대 2회 발동). 면역 제어 상태일 경우 은닉도 -10으로 변경. \[마도구\] 공격을 받은 후 은닉도 -5(턴마다 최대 3회 발동). 자신의 은닉도가 0이 된 후 상대가 \[목격 턴\] 및 추가 점수 획득(추가 점수 최대 4회 획득), \[목격 턴\] 종료 후 은닉도 회복

**돌아올 예정인 것**: 직접 행동 공격을 받을 시 역상성으로 간주. 스킬 효과가 1회 이상 향상할 경우 턴 종료 시 자신의 관측점 +1

**아직도 빛나는 것**: 턴 시작 시 제거 및 모든 적군에게 \[올려보기\] 상태 1스택 부여, 스킬 효과가 1/2회 향상할 경우 턴 시작 시 모든 적군에게 \[올려보기\] 2/3스택 부여. 공격 받은 후 공격자가 \[올려보기\] 상태일 경우 모든 적군에게 \[올려보기\] 상태 1스택 부여, 이후 공격자의 \[올려보기\] 상태 2스택 제거

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 상성이 아닌 공격을 받을 시 치명타 방어 100% 증가. 한 번에 받는 피해가 HP 30칸을 넘지 않는다. 잃은 HP가 20/40/100칸일 시 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 증가, 최종 피해 0%/40%/60% 증가. 이후 잃은 HP 100칸당 최종 피해 감소 5% 증가, 최종 피해 10% 증가(최대 6회 중첩) 잃은 HP가 40/100칸일 시 자신이 받는 효과 상승 1회/2회

**재구성**: 턴 시작 시 \[목격 턴\]이 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 및 이후 자신이 \[재구성·위력\] 2스택 획득

### 주문

**옛 영광의 과시 · 1단계**: 광역 피해, 모든 적군에게 150%의 정신 피해를 줌. 명중 후 적군이 \[빈자리\] 상태일 경우 현재 HP 40%의 추가 고정 피해를 주는 동시에 대상의 \[빈자리\] 제거, 그러지 않은 경우 대상에게 \[빈자리\] 상태 부여. 스킬 효과가 향상할 경우 피해 배율 50% 증가

### 최종 술식

**찬란한 바다로 귀환**: 광역 피해, 모든 적군에게 250%의 정신 피해를 줌, 모든 적군에게 \[보수주의\] 부여, 1턴간 지속. 스킬 효과가 2회 향상할 경우 \[보수주의\]는 2턴간 지속으로 변경

## 상태

- **마도구**: \[마도구\] 캐릭터 태그를 보유한 캐릭터
- **목격 턴**: 목격 턴에서 적은 공격 시전 불가. 목격 턴 진입 시 전투 턴 한도도 따라서 증가
- **올려보기**: 마법 위력 -15%, 술식 위력 -15%, 주는 고정 피해 -15%(해제 불가, 최대 5스택 중첩)
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **빈자리**: 태양의 충신이 보유자에게 추가 고정 피해를 줌
- **보수주의**: 추가 행동 시 치명타율 50% 감소, 치명타 피해 70% 감소

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| The Sun's Thrall | 太阳的宠臣 | 太陽的寵臣 | 太陽の寵臣 | 태양의 충신 |
