---
title: "지난날의 영광"
description: "지난날의 영광은 갈기의 게시판에 등장하며 정신 피해를 주는 야수 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Glory Days Manifest"
  - "舊日的榮耀"
  - "旧日的荣耀"
  - "旧日の栄光"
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
  - title: "Reverse: 1999 Wiki (Fandom), Glory Days Manifest (Enemy), 판 86803"
    url: https://reverse1999.fandom.com/wiki/Glory_Days_Manifest_(Enemy)?oldid=86803
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 야수 |
| 피해 유형 | 정신 |
| 등장 챕터 | [갈기의 게시판](/ko/enemies/manes-bulletin/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 지난날의 영광 | 갈기의 게시판 | 통찰III 60레벨 | 100,000,000 |

## 소개

> 비현실적인 존재. 나비 날개에 새의 발톱을 지닌 전사의 모습으로, 사라져 버린 영광에 영원히 집착하고 있다.
>
> "그러나 시든 아가베는 알고 있지, 나비가 된다는 건 불타 산산조각 나는 것뿐이라는 걸. 그러나 피비린내 나는 꿀은 알고 있지, 벌새가 된다는 건 승리라는 이름의 거짓에 불과하다는 걸."
>
> 그들은 말한다. 영광이란, 흑요석 칼날 끝에 떨어진 태양의 피라고.

## 스킬

### 패시브

**굴하지 않는 자의 반격**: 공격받은 후 은닉도 -2(턴마다 최대 5회 발동). 상성 공격을 받은 후 은닉도 -3(턴마다 최대 2회 발동). 제어 상태가 된 경우 은닉도 -10. \[속성 증가\] \[버프 상태\] 종류가 6/8보다 많은 유닛의 공격을 받을 시 은닉도 -3/6(턴마다 최대 6회 적용). 자신의 은닉도가 0이 되면 상대가 \[목격 턴\] 및 추가 점수 획득(추가 획득 점수 최대 4회), \[목격 턴\] 종료 후 은닉도 회복

**순교자의 포부**: 아군 사망 시 자신이 \[사수\] 1스택 획득

**의리 있는 자의 고집**: 공격 시 목표의 \[속성 증가\] \[버프 상태\] 수량이 8/6보다 낮을 경우 방어 무시율 10%/20% 증가. 턴 종료 시 해당 턴에 행동하지 않은 경우 \[울분\] 1스택 획득

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 상성이 아닌 공격을 받을 시 치명타 방어 100% 증가. 한 번에 받는 피해가 HP 30칸을 넘지 않는다. 잃은 HP가 20/40/100칸일 시 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 증가, 최종 피해 0%/40%/60% 증가. 이후 잃은 HP 100칸당 최종 피해 감소 5% 증가, 최종 피해 10% 증가(최대 6회 중첩) 잃은 HP가 40/100칸일 시 자신이 받는 효과 상승 1회/2회

**재구성**: 턴 시작 시 \[목격 턴\]이 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 및 이후 자신이 \[재구성·위력\] 2스택 획득

### 주문

**겁쟁이의 수난 · 1단계**: 단일 공격, 200%의 정신 피해를 줌, 자신의 능력 1회/2회 강화 시 추가로 50%/100%의 정신 피해를 줌. 필드에 영광의 그림자가 없을 경우 재소환

**용맹한 자의 대관식 · 1단계**: 단일 강화, 존재하는 아군 1명당 자신이 \[가시덤불\] 1스택 획득. 필드에 명성의 장례가 없을 경우 재소환

### 최종 술식

**두려움 없는 자의 돌격**: 광역 공격, 모든 적군에게 300%의 정신 피해를 줌, 주 목표의 \[속성 증가\] \[버프 상태\] 수량이 8보다 낮을 경우 \[마비\] 1스택 부여, 자신의 능력 1회/2회 강화 시 추가로 50%/100%의 정신 피해를 줌. 목표가 \[속성 증가\] \[버프 상태\]를 6/8가지 보유 시 정신 피해 100%/200% 감소

## 상태

- **목격 턴**: 목격 턴에서 적은 공격 시전 불가. 목격 턴 진입 시 전투 턴 한도도 따라서 증가
- **사수**: 치명타 방어 3% 증가, 최대 10스택 중첩.
- **울분**: 정신 방어, 현실 방어, 치명타 저항률 -5%, 최대 5스택 중첩.
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **가시덤불**: 상대에게 자신 공격×15%의 고정 피해 반사(중첩 가능, 최대 50스택 중첩, 해제 불가).
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Glory Days Manifest | 旧日的荣耀 | 舊日的榮耀 | 旧日の栄光 | 지난날의 영광 |
