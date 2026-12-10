---
title: "급성 선홍증·Ⅱ형"
description: "급성 선홍증·Ⅱ형은 갈기의 게시판에 등장하며 정신 피해를 주는 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "급성 선홍증·Ⅱ형의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Insatiable Bloodsucker Type II"
  - "急性猩紅症·Ⅱ型"
  - "急性猩红症·Ⅱ型"
  - "急性渇血症・Ⅱ型"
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
| 급성 선홍증·Ⅱ형 | 갈기의 게시판 | 통찰III 60레벨 | 200,000,000 | 1 |
| 급성 선홍증·Ⅱ형 | 갈기의 게시판 이벤트 모드 | 통찰III 60레벨 | 200,000,000 | 2 |

## 소개

> ‘오랫동안 뵙지 못한 삼촌이 내게 무도회 초대장과 피범벅이 된 송곳니를 보내왔다. 그 외딴 장원으로 가야 할까?’
>
> 이상이라는 진창 속을 한참 헤맨 끝에 비로소 깨달았다. 나는 이미 잘못된 길에 들어서 있었다는 걸.

## 스킬 세트 1

급성 선홍증·Ⅱ형 · 갈기의 게시판

### 패시브

**만석의 밤**: 턴 시작 시 자신의 모든 \[선홍의 수호\]를 제거하고 모든 적군에게 동일한 스택의 \[중독\](턴 종료 시 사용자 공격×30%의 고정 피해를 받음, 2턴간 지속) 부여, 이후 \[선홍의 수호\] 3스택 획득, 스킬 효과가 1/2회 증가한 경우 추가로 \[선홍의 수호\] 1/3스택 획득. 자신이 공격받은 후 자신의 \[선홍의 수호\] 1스택 제거

**끝없는 자손**: 최종 술식 시전 후 흡혈병자·II형 2명 소환(최대 2명), 스킬 효과가 2회 증가한 경우 더 강력한 흡혈병자·II형 소환. 턴 시작 시 다른 아군 유닛 1명당 \[안정\] 1스택 획득

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 단일 피해로 받는 피해가 HP 60단계를 초과하지 않음. HP를 20/40/100단계 잃었을 경우, 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 획득, 최종 피해 증가 0%/40%/60% 획득. 이후 HP를 100단계 잃을 때마다 최종 피해 감소 5%, 최종 피해 증가 10% 획득(최대 6회 획득). HP를 40/100단계 잃었을 경우, 자신의 효과 1회/2회 증가

**재구성**: 턴 시작 시 인내력 파괴 상태가 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 이후 자신이 추가로 \[재구성·위력\] 2스택 획득

**제어 면역**: \[제어\]의 영향을 받지 않음.

### 주문

**선홍의 침윤 · 1단계**: 단일 공격, 200%의 정신 피해를 주고 목표에게 \[용혈\] 2스택 부여. 스킬 효과가 증가한 경우 피해 배율 100% 증가

**첫 포옹 · 1단계**: 광역 공격, 모든 적군에게 150%의 정신 피해를 줌, 목표에게 \[용혈\] 1스택 부여. 스킬 효과가 증가한 경우 피해 배율 50% 증가

### 최종 술식

**연회를 빛낸 혈족**: 광역 공격, 모든 적군에게 200%의 정신 피해를 줌, 다른 아군 유닛 1명당 자신에게 \[조혈\] 1스택 부여. 이후 자신의 현실 방어, 정신 방어 40% 감소, 1턴간 지속. 스킬 효과가 2회 증가한 경우 피해 배율 100% 증가

## 스킬 세트 2

급성 선홍증·Ⅱ형 · 갈기의 게시판 이벤트 모드

### 패시브

**만석의 밤**: 턴 시작 시 자신의 모든 \[선홍의 수호\]를 제거하고 모든 적군에게 동일한 스택의 \[중독\](턴 종료 시 사용자 공격×30%의 고정 피해를 받음, 2턴간 지속) 부여, 이후 \[선홍의 수호\] 3스택 획득, 스킬 효과가 1/2회 증가한 경우 추가로 \[선홍의 수호\] 1/3스택 획득. 자신이 공격받은 후 자신의 \[선홍의 수호\] 1스택 제거

**끝없는 자손**: 최종 술식 시전 후 흡혈병자·II형 2명 소환(최대 2명), 스킬 효과가 2회 증가한 경우 더 강력한 흡혈병자·II형 소환. 턴 시작 시 다른 아군 유닛 1명당 \[안정\] 1스택 획득

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 단일 피해로 받는 피해가 HP 60단계를 초과하지 않음. HP를 30/60/120단계 잃은 경우 받는 고정 피해 30%/60%/96% 감소, 최종 피해 면역 20%/40%/60% 획득, 최종 피해 증가 0%/40%/60% 획득. 이후 HP를 80단계 잃을 때마다 최종 피해 감소 5%, 최종 피해 증가 10% 획득(최대 7회 획득). HP를 40/100단계 잃은 경우 자신의 효과 획득 1회/2회 증가

**재구성**: 턴 시작 시 인내력 파괴 상태가 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 이후 자신이 추가로 \[재구성·위력\] 2스택 획득

**제어 면역**: \[제어\]의 영향을 받지 않음.

### 주문

**선홍의 침윤 · 1단계**: 단일 공격, 200%의 정신 피해를 주고 목표에게 \[용혈\] 2스택 부여. 스킬 효과가 증가한 경우 피해 배율 100% 증가

**첫 포옹 · 1단계**: 광역 공격, 모든 적군에게 150%의 정신 피해를 줌, 목표에게 \[용혈\] 1스택 부여. 스킬 효과가 증가한 경우 피해 배율 50% 증가

### 최종 술식

**연회를 빛낸 혈족**: 광역 공격, 모든 적군에게 200%의 정신 피해를 줌, 다른 아군 유닛 1명당 자신에게 \[조혈\] 1스택 부여. 이후 자신의 현실 방어, 정신 방어 40% 감소, 1턴간 지속. 스킬 효과가 2회 증가한 경우 피해 배율 100% 증가

## 상태

- **선홍의 수호**: 일반 주문에 공격받을 시 치명타 저항률 +10%, 피해 감면 +10%(해제 불가, 중첩 가능)
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **안정**: 정신 피해에 공격받을 시 피해 감면 +30%(적용 후 1스택 감소)
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **용혈**: 피해 보너스 -20%, 피해 감면 -10%, 주는 고정 피해 -20%(최대 10스택 중첩)
- **조혈**: 피해 보너스 +5%, 마법 위력 +5%(해제 불가, 중첩 가능)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker Type II | 急性猩红症·Ⅱ型 | 急性猩紅症·Ⅱ型 | 急性渇血症・Ⅱ型 | 급성 선홍증·Ⅱ형 |
