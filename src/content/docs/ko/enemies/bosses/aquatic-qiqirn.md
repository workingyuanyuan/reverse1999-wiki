---
title: "수생 키키른"
description: "수생 키키른은 무의식 영역에 등장하며 현실 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Aquatic Qiqirn"
  - "水棲奇肯恩"
  - "水栖奇肯恩"
  - "水棲キキルン"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekwalkElementInfoMO.lua(무의식 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 53회차 EX-7 · 전투 1 | 무의식 영역 | 통찰III 45레벨 | 294,559 |

## 소개

> 차가운 수역에 서식하는 갯과 크리터.
>
> 이들은 겸손이라는 미덕을 육지에 전해줄 것이다.

## 스킬

### 패시브

**빙원의 엄폐Ⅱ**: 현실 피해 유형의 공격을 받을 경우 치명타 방어 25% 증가, 정신 피해 유형의 공격을 받을 경우 치명타 방어 25% 감소

공격받을 시 이번 공격에서 치명타가 발생하지 않을 경우 공격자에게 \[뒤덮인 눈\] 1스택 부여

**환경 적응**: 공격받은 후 피해 회복 10% 증가, 최대 5스택 중첩, 턴 종료 시 해당 상태 해제

### 주문

**꼬리의 공세 · 1단계**: 단일 공격, 200%의 현실 피해를 줌.

**꼬리의 공세 · 2단계**: 단일 공격, 250%의 현실 피해를 줌.

**쇄빙 다이빙 · 1단계**: 광역 공격, 120%의 현실 피해를 주고 명중 시 목표의 치명타율 20% 하락, 1회 공격 지속

**쇄빙 다이빙 · 2단계**: 광역 공격, 150%의 현실 피해를 주고 명중 시 목표의 치명타율 20% 하락, 1회 공격 지속

### 최종 술식

**열렬한 추격**: 단일 공격, 300%의 현실 피해를 줌. 자신이 잃은 HP의 40% 회복

## 상태

- **뒤덮인 눈**: 치명타 저항률 -7.5%, 피해 감면 +7.5%. 5스택 중첩 후 빙결로 변경 또는 이미 존재하는 빙결 1턴 연장(최종 술식 시전 시 제거)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Aquatic Qiqirn | 水栖奇肯恩 | 水棲奇肯恩 | 水棲キキルン | 수생 키키른 |
