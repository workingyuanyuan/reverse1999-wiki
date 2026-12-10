---
title: "아수라상·노"
description: "아수라상·노는 메아리의 섬 및 무의식 영역에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "아수라상·노의 스킬은 스테이지마다 다르다."
lastVerified: 2026-12-09
aliases:
  - "Asura Statue (Anger)"
  - "阿修羅像·怒"
  - "阿修罗像·怒"
  - "アシュラ像・恚"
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
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/), [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP | 스킬 세트 |
| --- | --- | --- | --- | --- |
| 천체의 흉조 10 | 메아리의 섬 | 통찰II 40레벨 | 38,590 | 1 |
| 54회차 EX-7 · 전투 1 | 무의식 영역 | 통찰III 45레벨 | 780,581 | 2 |

## 소개

> 싸움을 벌이는 석굴 안의 아수라상,
>
> 천 개의 손과 발을 지니고 있으며 인연에서 태어나 번개로 변한다.

## 스킬 세트 1

천체의 흉조 10 · 메아리의 섬

### 패시브

**철저한 와해Ⅱ**: 전투 진입 시 최대 HP×30%의 \[완만의 가호\] 획득(최대 1회 발동). \[완만의 가호\]를 잃으면 2턴간 \[취약\] 상태 진입.

### 주문

**분노의 상 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. HP 비율이 가장 낮은 단일 아군이 사용자 공격×40%의 HP를 회복.

**분노의 상 · 2단계**: 단일 공격, 225%의 현실 피해를 줌. HP 비율이 가장 낮은 단일 아군이 사용자 공격×60%의 HP를 회복.

**흉악의 상 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 대상의 치명타 피해 30% 감소, 1턴간 지속

**흉악의 상 · 2단계**: 광역 공격, 적군 2명에게 150%의 현실 피해를 줌. 명중 시 대상의 치명타 피해 30% 감소, 2턴간 지속

### 최종 술식

**선도 악도, 하늘도 덕도 아닌**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. \[보호막\] 상태가 아니면 자신 최대 HP×30%의 \[완만의 가호\] 획득. 3턴간 지속.

## 스킬 세트 2

54회차 EX-7 · 전투 1 · 무의식 영역

### 패시브

**철저한 와해Ⅱ**: 전투 진입 시 최대 HP×50%의 \[완만의 가호\] 획득(최대 1회 발동). \[완만의 가호\]를 잃으면 2턴간 \[취약\] 상태 진입.

### 주문

**분노의 상 · 1단계**: 단일 공격, 150%의 현실 피해를 줌. HP 비율이 가장 낮은 단일 아군이 사용자 공격×40%의 HP를 회복.

**분노의 상 · 2단계**: 단일 공격, 225%의 현실 피해를 줌. HP 비율이 가장 낮은 단일 아군이 사용자 공격×60%의 HP를 회복.

**흉악의 상 · 1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 대상의 치명타 피해 30% 감소, 1턴간 지속

**흉악의 상 · 2단계**: 광역 공격, 적군 2명에게 150%의 현실 피해를 줌. 명중 시 대상의 치명타 피해 30% 감소, 2턴간 지속

### 최종 술식

**선도 악도, 하늘도 덕도 아닌**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. \[보호막\] 상태가 아니면 자신 최대 HP×30%의 \[완만의 가호\] 획득. 3턴간 지속.

## 상태

- **완만의 가호**: 보호막: 치명타 방어 +20%, 턴 시작 시 잃은 HP의 10% 회복. 취약 상태에 빠지지 않음.
- **취약**: 피해 감면 -30%, 치명타 방어 -30%
- **보호막**: 지속시간 동안 피해 1회 방어.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Asura Statue (Anger) | 阿修罗像·怒 | 阿修羅像·怒 | アシュラ像・恚 | 아수라상·노 |
