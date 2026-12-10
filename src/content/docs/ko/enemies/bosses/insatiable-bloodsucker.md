---
title: "급성 선홍증"
description: "급성 선홍증은 갈기의 게시판에 등장하며 정신 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Insatiable Bloodsucker"
  - "急性猩紅症"
  - "急性猩红症"
  - "急性渇血症"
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
| 급성 선홍증 | 갈기의 게시판 | 통찰III 60레벨 | 100,000,000 |

## 소개

> "나도 진짜 흡혈귀 아저씨가 있었으면 좋겠어. 신문사 우편으로는 원고를 미루는 녀석들을 재촉할 수 없지만, 피의 날개와 송곳니라면 가능할지도 몰라."
>
> 간절히 바라기만 하면, 언젠가 이상이 실현되는 날을 볼 수 있을까.

## 스킬

### 패시브

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 상성이 아닌 공격을 받을 시 치명타 방어 100% 증가. 한 번에 받는 피해가 HP 30칸을 넘지 않는다. 잃은 HP가 20/40/100칸일 시 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 증가, 최종 피해 0%/40%/60% 증가. 이후 잃은 HP 100칸당 최종 피해 감소 5% 증가, 최종 피해 10% 증가(최대 6회 중첩) 잃은 HP가 40/100칸일 시 자신이 받는 효과 상승 1회/2회

**재구성**: 턴 시작 시 \[목격 턴\]이 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 및 이후 자신이 \[재구성·위력\] 2스택 획득

**밤의 날개 아래**: 공격받은 후 은닉도 -2 (턴마다 최대 5회 발동). 상성 공격을 받은 후 은닉도 -3 (턴마다 최대 2회 발동). 면역 제어 상태일 경우 은닉도 -10으로 변경. 광역 공격을 받은 후 은닉도 -2 (턴마다 최대 8회 발동). 자신의 은닉도가 0이 된 후 상대가 \[목격 턴\] 및 추가 점수 획득(추가 점수 최대 4회 획득), \[목격 턴\] 종료 후 은닉도 회복

**혈족 전파**: 턴 시작 시 아군 전장에 빈자리가 있을 경우 흡혈병자 최대 2명 소환. 턴 시작 시 \[피의 갈망\]이 6스택에 도달한 경우 술진 \[흡혈병\] 전개. 자신의 능력 2회 증가 시 \[피의 갈망\]이 5스택에 도달한 경우 술진 \[흡혈병\] 전개

**끝없는 흡혈**: 적군이 \[제어\]일 경우 \[피의 갈망\] 1스택 획득. 음송 상태의 캐릭터에게 공격받을 시 해당 캐릭터에게 \[음송 교란\] 1스택 부여. 턴 종료 시 모든 적군에게 \[피의 침식\] 2스택 부여. 자신의 기본 현실 및 정신 방어 20% 증가

### 주문

**선홍 침입 · 1단계**: 단일 공격, 250%의 정신 피해를 주고, 목표에게 \[피의 침식\] 5스택 부여. 자신의 능력 1회 이상 증가 시 추가로 100%의 정신 피해를 줌

**선혈 갈구 · 1단계**: 광역 공격, 모든 적군에게 150%의 정신 피해를 줌, 목표에게 \[피의 침식\] 3스택 부여. 자신에게 \[피의 갈망\] 1스택 부여. 자신의 능력 1회 이상 증가 시 추가로 60%의 정신 피해를 줌

### 최종 술식

**향연에 바치는 밤**: 광역 공격, 모든 적군에게 400%의 정신 피해를 줌, 목표의 \[피의 침식\] 1스택당 이번 공격의 정신 피해 10% 추가 증가. 공격 후 모든 적군에게 \[피의 침식\] 3스택 부여, 자신에게 \[피의 갈망\] 1스택 부여. 자신의 능력 2회 증가 시 추가로 150%의 정신 피해를 줌

## 상태

- **목격 턴**: 목격 턴에서 적은 공격 시전 불가. 목격 턴 진입 시 전투 턴 한도도 따라서 증가
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **피의 갈망**: 턴 시작 시 6스택에 도달한 경우 술진 \[흡혈병\] 전개(최대 6스택 중첩, 해제 불가). 자신의 능력 2회 상승 시 \[피의 갈망\]이 5스택에 도달한 경우 술진 \[흡혈병\] 전개
- **흡혈병**: \[술진\] 효과: 턴 시작 시 급성 선홍증 현실 방어 +30% 획득, 1턴간 지속. 턴 종료 시 모든 적군에게 최대 HP×30%의 고정 피해를 줌
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **음송 교란**: 3스택 중첩 시 2턴간 \[기절\] 상태 획득(해제 불가)
- **피의 침식**: 받는 치료 효과 -30%(효과 중첩 불가). 단일 턴 내 아군이 버프류, 카운터류 주문 혹은 최종 술식 누적 3회 이상 시전 시 10스택 감소(최대 20스택 중첩, 해제 불가)
- **술진**: 필드 효과, 필드 위 캐릭터에게 주는 영향 지속 가능(적군과 아군 모두에 1종의 술진만 존재 가능).
- **기절**: 행동 불가

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker | 急性猩红症 | 急性猩紅症 | 急性渇血症 | 급성 선홍증 |
