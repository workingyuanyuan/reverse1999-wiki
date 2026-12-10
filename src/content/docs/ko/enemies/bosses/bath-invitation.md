---
title: "‘목욕 초대’"
description: "‘목욕 초대’은(는) 메아리의 섬 및 무의식 영역에 등장하며 정신 피해를 주는 영혼 및 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "‘목욕 초대’의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "\"Bath Invitation\""
  - "“共浴邀約”"
  - "“共浴邀约”"
  - "「共浴の誘い」"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerConfig.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerEpisodeMo.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 영혼, 천체 |
| 피해 유형 | 정신 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/), [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 영감 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- | --- |
| 새 시대 선언자 SP-1 | 메아리의 섬 | 영혼 | 통찰III 45레벨 | 902,315 | 1 |
| 53회차 EX-7 · 전투 2 | 무의식 영역 | 천체 | 통찰III 45레벨 | 389,857 | 2 |

## 소개

> ‘아름다운 자’가 보낸 향기로운 초대.
>
> 욕조가 피의 호수가 되고, 향기로운 어깨는 썩으며, 기쁜 웃음은 슬픔에 가득 찬 비명이 된다. 순간의 아름다움, 영원의 대가.

## 스킬 세트 1

새 시대 선언자 SP-1 · 메아리의 섬

### 패시브

**직접 겪은 괴담**: 공격받은 후 스트레스 +10, 공격자에게 \[두려움\] 1스택 부여(턴마다 최대 3회 발동), 자신이 \[상태 이상\] 4개 이상 보유 시 해당 패시브 무효

**괴담 재현**: 공격 시 자신 공격×200%의 고정 피해를 줌

**접착력 저하**: 턴 종료 시 떨어진 찌꺼기 2개 소환

### 주문

**선홍색이 흐를 때 · 1단계**: 광역 공격, 적군 2명에게 100%의 정신 피해를 줌. 이후 목표에게 \[맹독 상처\] 1스택 부여

**선홍색이 흐를 때 · 2단계**: 광역 공격, 적군 2명에게 100%의 정신 피해를 줌. 이후 목표에게 \[맹독 상처\] 2스택 부여

**악취가 코를 찌를 때 · 1단계**: 광역 디버프, 모든 적군의 피해 20% 감소, 2턴간 지속

**악취가 코를 찌를 때 · 2단계**: 광역 디버프, 모든 적군의 피해 25% 감소, 2턴간 지속

### 최종 술식

**환멸 속에서 익사하라**: 광역 공격, 모든 적군에게 200%의 정신 피해를 줌. 이후 목표에게 \[맹독 상처\] 3스택 부여

## 스킬 세트 2

53회차 EX-7 · 전투 2 · 무의식 영역

### 패시브

**직접 겪은 괴담**: 공격받은 후 스트레스 +10, 공격자에게 \[두려움\] 1스택 부여(턴마다 최대 3회 발동), 자신이 \[상태 이상\] 4개 이상 보유 시 해당 패시브 무효

### 주문

**선홍색이 흐를 때 · 1단계**: 광역 공격, 적군 2명에게 100%의 정신 피해를 줌. 이후 목표에게 \[맹독 상처\] 1스택 부여

**선홍색이 흐를 때 · 2단계**: 광역 공격, 적군 2명에게 100%의 정신 피해를 줌. 이후 목표에게 \[맹독 상처\] 2스택 부여

**악취가 코를 찌를 때 · 1단계**: 광역 디버프, 모든 적군의 피해 20% 감소, 2턴간 지속

**악취가 코를 찌를 때 · 2단계**: 광역 디버프, 모든 적군의 피해 25% 감소, 2턴간 지속

### 최종 술식

**환멸 속에서 익사하라**: 광역 공격, 모든 적군에게 200%의 정신 피해를 줌. 이후 목표에게 \[맹독 상처\] 3스택 부여

## 상태

- **두려움**: 피해 감면 -5%, 턴 종료 시 보유의 현재 HP×3%의 고정 피해를 줌, 치료/버프/카운터/주문의 목표가 되면 해당 상태 1스택 해제. 턴 종료 시 10스택 달성 시 추가로 현재 HP 90%를 잃음(최대 10스택 중첩 가능)
- **맹독 상처**: 받는 고정 피해 10% 증가. 공격받을 시 추가로 자신 공격x20%의 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| "Bath Invitation" | “共浴邀约” | “共浴邀約” | 「共浴の誘い」 | ‘목욕 초대’ |
