---
title: "신앙의 이동"
description: "신앙의 이동은 갈기의 게시판에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Distortion of Faith"
  - "信仰的移位"
  - "信仰の変遷"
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
  - title: "Reverse: 1999 Wiki (Fandom), Distortion of Faith (Enemy), 판 86895"
    url: https://reverse1999.fandom.com/wiki/Distortion_of_Faith_(Enemy)?oldid=86895
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 등장 챕터 | [갈기의 게시판](/ko/enemies/manes-bulletin/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 신앙의 이동 | 갈기의 게시판 | 통찰III 60레벨 | 100,000,000 |

## 소개

> 비현실적인 존재. 그것은 신앙보다 더 깊이 마음에 스며들고, 전설보다 더 깊이 생각을 흔든다. 아름다운 노래처럼, 부드러운 말 한마디처럼, 어머니처럼, 맏언니처럼. 보이지 않는 손이 가슴을 살며시 스쳐 지나가듯 언제 어디서나 당신을 달래고, 위로한다.

## 스킬

### 패시브

**신앙 분리**: 피격 후 은닉도 -2(턴마다 최대 5회 발동). 상성 공격을 받을 시 은닉도 -3(턴마다 최대 2회 발동). 제어 상태 면역, 대신 은닉도 -10. 디버프 주문의 직접 시전 대상이 될 시 은닉도 -5. 자신의 은닉도가 사라지면 상대방이 \[목격 턴\]과 추가 점수 획득(추가 점수 최대 4회). \[목격 턴\] 종료 후 은닉도 회복

**의식 감염**: 피격 시 아군 1명당 자신의 피해 감면, 치명타 저항률, 치명타 방어 30% 증가. 아군이 없을 시 공격자의 마법 위력 -20%. 직접 시전한 디버프 주문의 목표가 될 경우 \[감염\] 1스택 획득. 최종 술식 시전 후 자신의 \[감염\] 제거

**이단 심판**: 공격 시 자신이 보유한 \[버프 상태\] 하나당 피해 50% 증가. 자신의 능력이 1회/2회 상승할 시 피해 증가 효과가 100%/200%로 변경

**초월**: 직접 행동 후 관측점 +1, 관측점 최대치 도달 시 최종 술식 시전

**행복**: 상성이 아닌 공격을 받을 시 치명타 방어 100% 증가. 한 번에 받는 피해가 HP 30칸을 넘지 않는다. 잃은 HP가 20/40/100칸일 시 받는 고정 피해 30%/60%/90% 감소, 최종 피해 면역 20%/40%/60% 증가, 최종 피해 0%/40%/60% 증가. 이후 잃은 HP 100칸당 최종 피해 감소 5% 증가, 최종 피해 10% 증가(최대 6회 중첩) 잃은 HP가 40/100칸일 시 자신이 받는 효과 상승 1회/2회

**재구성**: 턴 시작 시 \[목격 턴\]이 아니라면 \[재구성·신\] 1스택 획득. 또한 모든 아군 유닛에게 공유. 11턴 및 이후 자신이 \[재구성·위력\] 2스택 획득

### 주문

**심령의 파도 · 1단계**: 광역 공격, 2명의 적에게 200%의 정신 피해를 줌. 공격 후 복지의 전조 1개 소환. 자신의 능력이 최소 1회 상승할 시 60%의 추가 정신 피해를 줌

**부서진 낙원 · 1단계**: 광역 공격, 모든 적군에게 100%의 정신 피해를 줌. 목표에게 \[붕괴\] 상태 1스택 부여. 공격 후 은총의 표상 하나 소환. 자신의 능력이 최소 1회 상승할 시 40%의 추가 정신 피해를 주고 \[붕괴\] 상태 1스택 부여

### 최종 술식

**자유 의지 박멸**: 광역 공격, 모든 적군에게 160%의 정신 피해를 줌. 목표에게 \[붕괴\] 상태 2스택 부여. 아군 1명당 100%의 추가 정신 피해를 줌. 자신의 능력이 2회 상승할 시 100%의 추가 정신 피해를 주고 \[붕괴\] 상태 2스택 부여

## 상태

- **목격 턴**: 목격 턴에서 적은 공격 시전 불가. 목격 턴 진입 시 전투 턴 한도도 따라서 증가
- **감염**: 턴 종료 시 자신 최대 HP)5%의 고정 피해를 받음(중첩 가능).
- **재구성·신**: 마법 위력 +5%, 최종 술식 위력 +5%, 피해 감면 +5%(효과 중첩 가능, 해제 불가)
- **재구성·위력**: 마법 위력 +5%, 최종 술식 위력 +5%(효과 중첩 가능, 해제 불가)
- **붕괴**: 치명타율 -30%, 치명타 피해 -30%, 피해 감면 -15%(중첩 가능, 버프 주문의 대상이 될 시 1스택 제거, 버프 주문 시전 후 3스택 제거)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Distortion of Faith | 信仰的移位 | 信仰的移位 | 信仰の変遷 | 신앙의 이동 |
