---
title: "재건의 손·아니무스"
description: "재건의 손·아니무스는 무의식 영역에 등장하며 현실 피해를 주는 지능 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Manus Vindictae - Animus"
  - "重塑之手·阿尼姆斯"
  - "アニムス"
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
| 영감 | 지능 |
| 피해 유형 | 현실 |
| 등장 챕터 | [무의식 영역](/ko/enemies/limbo/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 52회차 EX-7 · 전투 2 | 무의식 영역 | 통찰III 45레벨 | 374,263 |

## 소개

> 재건의 이념을 끝까지 관철하는 충실한 사도.
>
> 그녀는 냉정하고 자제심이 강하며, 주도면밀하고 원대한 뜻을 품었다. 부활의 어머니에게 충성하는 최초의 신봉자 중 한 명으로, 이곳 빙원에 자신의 일생을 바쳤다.
>
> 다만 그녀의 피와 눈물을 본 사람이 없어, 대부분 그녀의 지적을 남극에서 오래 지낸 미치광이의 헛소리로만 여길 뿐이다.

## 스킬

### 패시브

**맹목적 복종**: 턴 종료 시 자신에게 \[축복 찬미\] 상태 부여, 1턴간 지속. 단일 최종 술식 공격을 받은 후 \[축복 찬미\] 상태 잃음

**낙원 메아리**: 턴 시작 시 랜덤 적군 목표에게 1턴간 \[낙원 메아리\] 상태 부여. 턴 종료 시 해당 목표가 \[상태 이상\]을 2가지 또는 2스택 보유할 때마다 대상에게 \[수호의 성소\] 1회 사용, 턴마다 최대 3회 발동

### 주문

**수호의 성소 · 1단계**: 단일 공격, 200%의 현실 피해를 줌. \[축복 찬미\] 상태에서 목표가 받는 피해 20% 추가 증가, 2턴간 지속

**수호의 성소 · 2단계**: 단일 공격, 250%의 현실 피해를 줌. \[축복 찬미\] 상태에서 목표가 받는 피해 20% 추가 증가, 2턴간 지속

**총괄 술식 · 1단계**: 광역 공격, 적군 2명에게 150%의 현실 피해를 줌. 목표에게 랜덤으로 \[상태 이상 집합\] 중 2가지 부여, 2턴간 지속. \[축복 찬미\] 상태에서 목표에게 랜덤으로 \[상태 이상 집합\] 중 1가지 부여, 2턴간 지속

**총괄 술식 · 2단계**: 광역 공격, 적군 2명에게 225%의 현실 피해를 줌. 목표에게 랜덤으로 \[상태 이상 집합\] 중 3가지 부여, 2턴간 지속. \[축복 찬미\] 상태에서 목표에게 랜덤으로 \[상태 이상 집합\] 중 1가지 부여, 2턴간 지속

### 최종 술식

**‘영원’한 신도**: 광역 강화, 모든 아군에게 \[축복 찬미\] 상태 부여, 3턴간 지속

## 상태

- **축복 찬미**: 일반 주문 직접 사용 시 50% 확률로 1회 추가 시전, 추가 행동으로 간주
- **낙원 메아리**: 아니무스 표식을 받으면 턴 종료 시 자신이 보유한 \[상태 이상\] 수량에 따라 아니무스의 공격을 받음, 해제 불가(최대 3회 발동)
- **수호의 성소**: 단일 공격, 200%의 현실 피해를 줌. \[축복 찬미\] 상태에서 목표가 받는 피해 20% 추가 증가, 2턴간 지속
- **상태 이상 집합**: \[상처\], \[오염\], \[중독\], \[부식\], \[출혈\] 총 5종 효과(보유하지 않은 효과 우선 부여)
- **상처**: 공격받을 시 추가로 자신 공격×20%의 고정 피해를 받음.
- **오염**: 행동 후 사용자 공격×20%의 고정 피해를 받음(중첩 가능)
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **부식**: 턴 종료 시 현재 HP에 따른 고정 피해를 받음.
- **출혈**: 행동 후 사용자 공격×100%의 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Manus Vindictae - Animus | 重塑之手·阿尼姆斯 | 重塑之手·阿尼姆斯 | アニムス | 재건의 손·아니무스 |
