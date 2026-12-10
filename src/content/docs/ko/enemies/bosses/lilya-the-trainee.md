---
title: "공군 사관생·릴리아"
description: "공군 사관생·릴리아는 3RD에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Lilya the Trainee"
  - "實習空軍·紅弩箭"
  - "实习空军·红弩箭"
  - "空軍見習い・リーリャ"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 메인 스토리 스테이지의 순서(스테이지 코드)"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [3RD 아무것도 아닌 이야기](/ko/enemies/3rd/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 3RD-15 | 스토리 모드 | 통찰I 30레벨 | 10,638 |
| 3RD-15 | 하드 모드 | 통찰I 40레벨 | 15,070 |

## 소개

> 제노의 공군 사관생, 거만한 조종사이다.
>
> 그녀 덕분에 아카데미는 더욱 상세한 비행 매뉴얼을 만들 수 있었다. 예를 들어, 음료수 휴대 금지, 저공에서 고도 회전 금지 등이 있다.

## 스킬

### 패시브

**커지는 분노**: 턴 종료 시 주는 피해 5% 증가,

받는 피해 5% 감소.

**연속 행동Ⅰ**: 행동 횟수 +1

**제어 내성**: 턴 종료 시 \[제어\] 중인 경우,

자신에게 \[제어 내성\] 1스택 부여.

### 주문

**저공비행 · 1단계**: 단일 공격, 160%의 현실 피해를 줌.

치명타 시 이번 공격의 방어 무시율

50% 증가.

**선회하기 · 1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

### 최종 술식

**능숙하지 않은 스킬**: 단일 공격, 450%의 현실 피해를 줌.

이번에 주는 피해×50%의 HP 회복.

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 내성**: 4스택 중첩 후 제어 면역으로 변경.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Lilya the Trainee | 实习空军·红弩箭 | 實習空軍·紅弩箭 | 空軍見習い・リーリャ | 공군 사관생·릴리아 |
