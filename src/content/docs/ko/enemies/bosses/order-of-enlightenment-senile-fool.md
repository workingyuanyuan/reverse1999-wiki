---
title: "계명회·어리석은 노인"
description: "계명회·어리석은 노인은 각성 영역에 등장하며 현실 피해를 주는 암석 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Order of Enlightenment · Senile Fool"
  - "啟明會·癡人老者"
  - "启明会·痴人老者"
  - "イルミナシオン・愚か者の老人"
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
| 피해 유형 | 현실 |
| 등장 챕터 | [각성 영역](/ko/enemies/lucidscape/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 12회차 EX-3 · 전투 2 | 각성 영역 | 통찰III 20레벨 | 506,406 |

## 소개

> 계명회의 신도 마도술에 집착하는 위험한 노인.
>
> 금지된 것에 대한 집착은 그의 남은 삶을 지탱하고, 믿음은 그 늙은 몸에 다시 한 번 활력을 불어넣었다.

## 스킬

### 패시브

**슬픔에 빠진 자**: 공격 시 임의의 목표가 \[상태 이상\]일 경우 공격 후 자신은 \[견고\] 1스택 획득, 최대 5스택 획득

**헌정한 자**: 공격 명중 시 2턴간 랜덤으로 목표에게 \[디버프 집합\] 중 1종류의 효과 부여

### 주문

**한 번의 고해 · 1단계**: 자신 카운터, \[도발\] 상태 진입,

받는 피해 40% 감소. 1턴간 지속.

**한 번의 고해 · 2단계**: 자신 카운터, \[도발\] 상태 진입,

받는 피해 40% 감소. 2턴간 지속.

**한 마디 훈계 · 1단계**: 단일 공격, 180%의 현실 피해를 줌. 명중 시 목표가 3개 이상의 \[상태 이상\] 보유 시 대상에게 \[쇠약\] 1스택 부여

**한 마디 훈계 · 2단계**: 단일 공격, 220%의 현실 피해를 줌. 명중 시 목표가 3개 이상의 \[상태 이상\] 보유 시 대상에게 \[쇠약\] 1스택 부여

### 최종 술식

**타오르는 경건함**: 광역 공격, 모든 적군에게 150%의 현실 피해를 줌, 명중 시 목표에게 \[쇠약\] 2스택 부여. 공격 후 임의의 목표 HP가 80% 이하일 경우 1회 추가 시전

## 상태

- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **디버프 집합**: 치명타 방어 -30%, 현실 방어 -20%, 정신 방어 -20%, \[실명\], \[흐림\], \[열상Ⅰ\] 총 6종 효과(보유하지 않은 효과 우선 부여)
- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)
- **실명**: 단일 공격 시 피해 보너스 -30%
- **흐림**: 광역 공격 시 피해 보너스 -30%
- **열상Ⅰ**: 공격받을 시 추가로 사용자 공격×20%의 고정 피해를 받음

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Order of Enlightenment · Senile Fool | 启明会·痴人老者 | 啟明會·癡人老者 | イルミナシオン・愚か者の老人 | 계명회·어리석은 노인 |
