---
title: "실뭉치 카벙클 무리"
description: "실뭉치 카벙클 무리는 각성 영역에 등장하며 정신 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Groupbunclew"
  - "線團卡邦克魯群"
  - "线团卡邦克鲁群"
  - "糸玉カーバンクルの群れ"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: WeekWalk_2HeartResultView.lua(각성 영역)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 암석 |
| 피해 유형 | 정신 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 1회차 EX-3 · 전투 2 | 각성 영역 | 통찰III 20레벨 | 79,031 |

## 소개

> 미세입자를 먹고 있는 크리터 무리,
>
> 사실 크리터들은 글을 읽을 줄 모른다.
>
> 하지만 신문지를 들고 있는 저 녀석은
>
> 꽤 똑똑해 보인다.

## 스킬

### 패시브

**예민한 후각**: HP가 30%보다 낮은 적군 공격 시 주는 피해 15% 증가.

### 주문

**폴짝폴짝 · 1단계**: 단일 공격, 200%의 정신 피해를 줌.

**폴짝폴짝 · 2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상의 열정 -1

**시끌시끌 · 1단계**: 광역 공격, 적군 2명에게 150%의

정신 피해를 줌.

**시끌시끌 · 2단계**: 광역 공격, 적군 2명에게 225%의

정신 피해를 줌.

### 최종 술식

**쓰레기장에서 함께 놀기**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[침묵\] 상태 부여

## 상태

- **침묵**: 버프, 디버프, 치료, 카운터 유형 일반 주문 사용 불가.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Groupbunclew | 线团卡邦克鲁群 | 線團卡邦克魯群 | 糸玉カーバンクルの群れ | 실뭉치 카벙클 무리 |
