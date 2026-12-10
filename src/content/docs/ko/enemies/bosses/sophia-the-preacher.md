---
title: "전도자·소피아"
description: "전도자·소피아는 무의식 영역에 등장하며 정신 피해를 주는 영혼 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Sophia the Preacher"
  - "傳道者·蘇菲亞"
  - "传道者·苏菲亚"
  - "伝道者・ソフィア"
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
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 55회차 EX-7 · 전투 1 | 무의식 영역 | 통찰III 45레벨 | 736,531 |

## 소개

> 익숙했던 얼굴이 낯설게 변했다.
>
> 이제 와서 다시 ‘선택’을 논해봤자 당신에게든 그녀에게든 더 이상 중요하지 않은 듯하다.

## 스킬

### 패시브

**석상의 가호**: 턴 시작 시 \[현실 가호\] \[정신 가호\] 중 1종 랜덤 획득. \[무리수의 승화\] 소실 시 최대 HP 50%를 잃음

**제어 적응**: 턴 종료 시 자신이 \[제어\] 상태일 경우 3턴간 \[제어 면역\] 획득

**지난날의 고통**: \[무리수의 승화\] 상태에서 공격 후 목표에게 랜덤으로 \[상태 이상 집합\] 중 1가지 부여, 1턴간 지속

### 주문

**과거 내려놓기 · 1단계**: 단일 공격, 100%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×30%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[마비\] 1스택 부여

**과거 내려놓기 · 2단계**: 단일 공격, 120%의 정신 피해를 줌. 이번 공격으로 목표에게 공격×40%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[마비\] 1스택 부여

**속마음 · 1단계**: 광역 공격, 적군 2명에게 100%의 정신 피해를 줌. 이번 공격으로 목표에게 현재 HP 6%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[쇠약\] 1스택 부여

**속마음 · 2단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 이번 공격으로 목표에게 현재 HP 8%의 고정 피해를 줌. 자신이 \[무리수의 승화\] 상태일 경우 이번 공격으로 목표에게 \[쇠약\] 1스택 부여

### 최종 술식

**그녀가 ‘믿는’ 것**: 자신 강화, \[무리수의 승화\] 상태 획득

## 상태

- **현실 가호**: 현실 피해를 받은 후 반격 진행, 정신 피해를 받은 후 해제됨
- **정신 가호**: 정신 피해를 받은 후 반격 진행, 현실 피해를 받은 후 해제됨
- **무리수의 승화**: 자신 최대 HP×50%의 피해를 막음. 행동 횟수+1, 단 열정 획득 불가, 턴 종료 시 광역 공격 1회 진행(해제 불가, 보호막과 중첩하지 않음)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 면역**: \[제어\]의 영향을 받지 않음(해제 불가)
- **상태 이상 집합**: \[상처\], \[오염\], \[중독\], \[부식\], \[출혈\] 총 5종 효과(보유하지 않은 효과 우선 부여)
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.
- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)
- **상처**: 공격받을 시 추가로 자신 공격×20%의 고정 피해를 받음.
- **오염**: 행동 후 사용자 공격×20%의 고정 피해를 받음(중첩 가능)
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **부식**: 턴 종료 시 현재 HP에 따른 고정 피해를 받음.
- **출혈**: 행동 후 사용자 공격×100%의 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Sophia the Preacher | 传道者·苏菲亚 | 傳道者·蘇菲亞 | 伝道者・ソフィア | 전도자·소피아 |
