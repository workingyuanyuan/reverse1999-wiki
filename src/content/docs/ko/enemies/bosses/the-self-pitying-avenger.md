---
title: "자기연민자"
description: "자기연민자는 갈기의 게시판에 등장하며 정신 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "The Self-Pitying Avenger"
  - "自我同情者"
  - "自己憐憫者"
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

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 자기연민자 | 갈기의 게시판 | 통찰III 60레벨 | 100,000,000 |

## 소개

> 비현실적인 존재. 구별되지 않는 부름으로 구성되어 있으며, 폐쇄된 구체 안에서는 자신의 목소리만 메아리칠 뿐이다.
>
> "영광스럽고, 위대하며, 진보적이고, 모범적이며, 위세 당당하고, 영원불멸한... 죽은 자들의 휘장."
>
> 당신은 더 멀리, 더 멀리 나아가야 한다.

## 스킬

### 패시브

**굉장한 기세**: 전투 진입 시 \[림보 폼\] 1스택 획득. 턴 시작 시 \[림보 폼\] 1스택당 \[힘찬 선포\] 1스택 획득. 턴 시작 시 자신의 스킬 효과가 2회 상승하였으며 영감 나약 상태가 아니라면 \[힘찬 선포\] 2스택 획득

**날조 도우미**: 턴 종료 시, 번갈아가며 왜곡된 관점과 동요하는 감정 소환. 아군이 없을 시 동시에 소환하고 \[림보 폼\] 1스택 감소

**침묵**: 영감 나약 상태 진입 시 HP를 잃고, 적군의 \[마음의 동요\] 1스택 감소. 2턴 후 회복

턴 시작 시, 영감 나약에서 회복되면 되면 자신의 영감 약점이 천체/암석 중 하나로 전환

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**제어 면역**: \[제어\]의 영향을 받지 않음.

**재구성**: 턴 시작 시 인내력 파괴 상태가 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 이후 자신이 추가로 \[재구성·위력\] 2스택 획득

**행복**: 단일 피해로 받는 피해가 HP 30단계를 초과하지 않음. HP를 20/40/100단계 잃었을 경우, 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 획득, 최종 피해 증가 0%/40%/60% 획득. 이후 HP를 100단계 잃을 때마다 최종 피해 감소 5%, 최종 피해 증가 10% 획득(최대 6회 획득). HP를 40/100단계 잃었을 경우, 자신의 효과 1회/2회 증가

### 주문

**모든 것이 실현되기 전에 · 1단계**: 광역 공격, 모든 적군에게 200%의 정신 피해를 줌, 스킬 효과가 1회 상승할 경우 추가로 100%의 정신 피해를 줌. 이후 \[힘찬 선포\] 5스택을 보유하고 있을 경우 \[힘찬 선포\] 5스택을 소모하여 스킬 2 공격을 추가로 발동

**모든 것이 잊혀진 후 · 1단계**: 광역 공격, 모든 적군에게 150%의 정신 피해를 줌. 스킬 효과가 1회 상승할 경우 추가로 100%의 정신 피해를 줌. 명중 후 모든 적군에게 \[마음의 동요\] 1스택 부여, 2턴간 지속. \[힘찬 선포\] 5스택을 보유하고 있을 경우 \[힘찬 선포\] 5스택을 소모하여 스킬 1 공격을 추가로 발동

### 최종 술식

**함께 내일을 향해**: 광역 공격, 모든 적군에게 400%의 정신 피해를 줌. 모든 \[림보 폼\]을 소모하며 스택당 피해 배율이 100% 증가하고 모든 적군에게 \[마음의 동요\] 2스택 부여, 2턴간 지속. 이후 \[림보 폼\] 1스택 획득. 스킬 효과가 2회 상승하면 \[림보 폼\] 2스택 획득으로 변경

## 상태

- **림보 폼**: 치명타 저항+40%, 치명타 방어+40%, 받는 고정 피해 40% 감소 (해제 불가, 최대 2스택 중첩 가능)
- **힘찬 선포**: 5스택 도달 시 자기연민자에게 추가 공격 부여(최대 5스택 중첩 가능)
- **마음의 동요**: 턴 종료 시 최대 HP 10% 잃음(해제 불가, 최대 5스택 중첩, 스택당 지속 시간 개별 계산, 턴당 1회, 치료 주문 영향을 받은 후 1턴 감소)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| The Self-Pitying Avenger | 自我同情者 | 自我同情者 | 自己憐憫者 | 자기연민자 |
