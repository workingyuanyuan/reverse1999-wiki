---
title: "고난의 재구성·산토스"
description: "고난의 재구성·산토스는 8TH에 등장하며 현실 피해를 주는 나무 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "표시한 HP는 HP 게이지 한 줄의 값이며, 이 보스는 같은 HP의 게이지가 2줄 있다."
lastVerified: 2026-12-09
aliases:
  - "Santos, Reborn in Suffering"
  - "苦難再造·桑托斯"
  - "苦难再造·桑托斯"
  - "苦難の再造・サントス"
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
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 등장 챕터 | [8TH 슬픈 열대](/ko/enemies/8th/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 8TH-19 | 스토리 모드 | 통찰III 1레벨 | 42,531 × 2줄 |
| 8TH-19 | 하드 모드 | 통찰III 30레벨 | 45,365 × 2줄 |

## 소개

> 고난과 피를 바쳐 만든 야성의 육체로 고통 받는 자들에게 한순간의 희망을 가져다준다.
>
> 인간의 오열은 피가 되어 목구멍으로 솟아오르지만, 운명은 자비를 베풀지 않으며 신은 보지 않는다.

## 스킬

### 패시브

**거짓된 은혜**: 첫 턴 시작 시 적군의 주문 더미에 \[빈 탄피\] 12장 추가

**핏빛 보답**: 턴 종료 시 적군 1번 위치에게 캐릭터에게 \[핏빛\] 1스택 부여

**돌풍**: 2단계 진입 시 분노와 증오의 허영 소환, 자신의 \[음송\] 상태를 잃고 2턴간 \[영리\] 상태 진입

### 주문

**불행한 재난 · 1단계**: 단일 공격, 200%의 현실 피해를 줌, 적군의 주문 더미에 \[빈 탄피\] 2장 추가

**포악한 환희 · 1단계**: 자신 음송, 자신이 \[폭풍의 춤\] 상태 진입

### 최종 술식

**사악·가짜 영혼의 제사**: 광역 공격, 350%의 현실 피해를 줌. 1턴간 \[영리\] 상태 진입

## 상태

- **빈 탄피**: 아무런 효과도 없는 주문(사용 후 소멸, 행동 횟수 1 소모)
- **핏빛**: 공격 +10%, 피해 감면 -10%, 흡혈률 +10%
- **영리**: 모든 최종 술식이 아닌 공격을 회피.
- **폭풍의 춤**: 턴 시작 후 해당 음송 상태일 경우 모든 적군에게 200%의 현실 피해를 줌. 적군의 랜덤 주문 1장을 \[폐기\] 효과로 덮어쓰기
- **폐기**: 주문 태그 덮어쓰기, 주문 사용 후 주문 1장 폐기, 최종 술식 폐기 불가(다른 주문 태그 덮어쓰기 효과와 중첩 가능)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Santos, Reborn in Suffering | 苦难再造·桑托斯 | 苦難再造·桑托斯 | 苦難の再造・サントス | 고난의 재구성·산토스 |
