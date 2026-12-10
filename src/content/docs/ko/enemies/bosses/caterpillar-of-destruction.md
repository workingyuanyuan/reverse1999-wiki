---
title: "괴멸의 궤도"
description: "괴멸의 궤도는 갈기의 게시판에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Caterpillar of Destruction"
  - "毀滅的履帶"
  - "毁灭的履带"
  - "破滅の履帯"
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
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [갈기의 게시판](/ko/enemies/manes-bulletin/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 괴멸의 궤도 | 갈기의 게시판 | 통찰III 60레벨 | 100,000,000 |

## 스킬

### 패시브

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 상성이 아닌 공격을 받을 시 치명타 방어 100% 증가. 한 번에 받는 피해가 HP 30칸을 넘지 않는다. 잃은 HP가 20/40/100칸일 시 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 증가, 최종 피해 0%/40%/60% 증가. 이후 잃은 HP 100칸당 최종 피해 감소 5% 증가, 최종 피해 10% 증가(최대 6회 중첩) 잃은 HP가 40/100칸일 시 자신이 받는 효과 상승 1회/2회

**재구성**: 턴 시작 시 \[목격 턴\]이 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 및 이후 자신이 \[재구성·위력\] 2스택 획득

**포화의 비**: 피격 후 은닉도 -2(턴마다 최대 5회 발동). 상성 공격을 받을 시 은닉도 -3(턴마다 최대 2회 발동). 제어 상태 면역, 대신 은닉도 -10. 상성 광역 공격을 받을 시 은닉도 -2(턴마다 최대 6회 발동). 자신의 은닉도가 사라지면 상대방이 \[목격 턴\]과 추가 점수 획득(추가 점수 최대 4회). \[목격 턴\] 종료 후 은닉도 회복

**증원**: 턴 시작 시 2명의 괴멸의 신도를 소환. 자신의 능력이 최소 1회 상승 시 괴멸의 신도 1명과 괴멸의 사냥개 1마리로 변경. 아군 퇴장 시 \[달갑지 않은 포효\] 획득. 8스택 도달 시 \[노출\] 획득, 또한 현재 최고 레벨의 \[강화 탄두\] 제거

**참호 엄호**: 상성 외 단일 공격을 받을 시 받는 피해 감면 25% 증가. 턴 시작 시 \[엄호\] 1스택 획득. 자신의 능력이 2회 상승 시 추가로 \[엄호\] 1스택 획득

### 주문

**화력 억제 · 1단계**: 광역 공격, 모든 적에게 200%의 현실 피해를 줌

자신의 능력이 1회 상승 시 추가로 80%의 현실 피해를 줌.

자신의 능력이 2회 상승 시 \[신속 장전\] 1스택 획득

**무한한 탄약 · 1단계**: 자신 음송, 음송 상태를 획득하고 순서대로 \[강화 탄두\] 1종을 장전.

자신의 능력이 최소 1회 상승 시 모든 아군에게 \[엄호\] 1스택 부여

### 최종 술식

**전쟁의 굉음곡**: 광역 공격, 2명의 적군 목표에게 450%의 현실 피해를 줌. 목표가 \[상태 이상\] \[제어\] 중일 시 추가로 목표에게 최대 HP 20%의 고정 피해를 줌.

자신의 능력이 1회 상승 시 추가로 150%의 현실 피해를 주고 대상의 \[엄호\] 제거

자신의 능력이 2회 상승 시 이번 공격으로 50%의 피해 보너스 획득

## 상태

- **목격 턴**: 목격 턴에서 적은 공격 시전 불가. 목격 턴 진입 시 전투 턴 한도도 따라서 증가
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **달갑지 않은 포효**: 8스택 도달 시 \[노출\] 획득. 또한 현재 최고 레벨의 \[강화 탄두\] 제거
- **노출**: 획득 시 보유한 \[엄호\] 해제, 피해 감면 -70%
- **강화 탄두**: 총 4종류: \[강화 탄두Ⅰ\] \[강화 탄두Ⅱ\] \[강화 탄두Ⅲ\] \[강화 탄두Ⅳ\]. 장전 시 하급 탄두가 우선되며, 제거 시 고급 탄두가 우선된다.
- **엄호**: 획득 시 보유한 \[노출\] 해제, 스택당 피해 감면 +30%, 피격 후 1스택 감소, 최대 3스택 중첩 가능
- **신속 장전**: 턴 종료 시 \[무한한 탄약\] 1회 시전(효과 중첩 불가, 해제 불가, 최대 2스택 중첩)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **강화 탄두Ⅰ**: 공격 후 대상의 피해 감면 20% 감소, 2턴 지속. 최종 술식 시전 후 해당 탄두 제거
- **강화 탄두Ⅱ**: 공격 후 목표에게 \[쇠약\] 1스택 부여. 최종 술식 시전 후 해당 탄두 제거
- **강화 탄두Ⅲ**: 공격 후 목표에게 \[마비\] 1스택 부여. 최종 술식 시전 후 해당 탄두 제거
- **강화 탄두Ⅳ**: 공격 시 자신의 방어 무시율 +30%, 최종 술식 시전 후 해당 탄두 제거
- **무한한 탄약**: 자신 음송, 음송 상태를 획득하고 순서대로 \[강화 탄두\] 1종을 장전.

  자신의 능력이 1회 상승 시 모든 아군에게 \[엄호\] 1스택 부여
- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Caterpillar of Destruction | 毁灭的履带 | 毀滅的履帶 | 破滅の履帯 | 괴멸의 궤도 |
