---
title: "메디슨 포켓"
description: "메디슨 포켓은 정신 피해를 주고 팀을 치료하며 적을 기절시키는 6성 야수 영감 마도학자로, 광상이 있다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "메디슨 포켓의 광상은 HP를 대가로 힘을 얻는다. 레벨 2부터는 주문을 쓸 때 자신의 현재 HP 일부를 소모하고, 레벨 3에서는 연금 용기를 쓸 때마다 아군 전체가 현재 HP의 10%를 잃는다."
lastVerified: 2026-11-22
aliases:
  - "Medicine Pocket"
  - "兔毛手袋"
  - "メディスンポケット"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Medicine Pocket.png"
    url: https://reverse1999.fandom.com/wiki/File:Medicine_Pocket.png
  - title: "이미지 파일, 2023-10-25 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/fd/Medicine_Pocket.png/revision/latest?cb=20231025005710
sources:
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: 캐릭터, 스킬, 광상 테이블"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: 영어 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/configs/language/language_en.json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: SkillConfig.lua(레벨과 통찰별 능력치)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: HeroMo.lua(능력치 화면의 기본 수치)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom), Medicine Pocket, 판 88067"
    url: https://reverse1999.fandom.com/wiki/Medicine_Pocket?oldid=88067
---

![메디슨 포켓 전신 일러스트](/art/characters/medicine-pocket.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 6성 |
| 영감 | 야수 |
| 피해 유형 | 정신 |
| 태그 | 치료, 보조, 제어 |
| 생일 | 11월 24일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [두려워하는 조개껍데기](/ko/psychubes/cracks-in-the-shell/), [올드앤뉴 멜로디](/ko/psychubes/melodies-old-and-new/), [직접 맛본 쓴맛](/ko/psychubes/you-deserve-it/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [우주를 찍는 자](/ko/garments/store/), [영생은 덧없다](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/medicine-pocket/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,508 | 241 | 126 | 126 | 273 |
| 0 | 30 | 2,289 | 367 | 191 | 191 | 273 |
| 1 | 40 | 3,837 | 614 | 319 | 319 | 309 |
| 2 | 50 | 5,722 | 916 | 475 | 475 | 345 |
| 3 | 60 | 6,732 | 1,077 | 559 | 559 | 381 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 본래 습관

**1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**3단계**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

### 연금 용기

**1단계**: 광역 치료, 모든 아군이 사용자

공격×80%의 HP 회복.

\[견고\] 1스택 추가 부여.

**2단계**: 광역 치료, 모든 아군이 사용자

공격×120%의 HP 회복.

\[견고\] 1스택 추가 부여.

**3단계**: 광역 치료, 모든 아군이 사용자

공격×200%의 HP 회복.

\[견고\] 1스택 추가 부여.

## 최종 술식: 26개의 2차 반응

단일 공격, 450%의 정신 피해를 줌. 명중 시 목표에게 1턴간 \[기절\] 부여. 공격 후 자신의 열정 +1

## 계승

**통찰 1 · 숲의 방울**: 최종 술식 시전 후 모든 아군이 메디슨 포켓 공격×80%의 HP 회복.

**통찰 2 · 숲의 방울Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

**통찰 3 · 숲의 방울Ⅲ**: 자신의 HP 비율이 50%보다 낮을 경우, 치료율 10% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 18,000, 야수의 서 낱장 ×6, 부서진 뼛조각 ×6, 투박한 은괴 ×5 |
| 2 | 50 | 톱니 동전 40,000, 야수의 서 두루마리 ×10, 행운의 주문 ×6, 황금 펜듈럼 ×3 |
| 3 | 60 | 톱니 동전 200,000, 야수의 서 전권 ×16, 침대 밑 괴물 ×5, 황금 양털 ×3 |

## 형상

**형상 1**: **숲의 방울**회복량이 메디슨 포켓 공격×120%의 HP까지 증가.

**형상 2**: **연금 용기** 주문 1/2/3단계 시 모든 아군 회복량이 공격×90/135/220%의 HP까지 증가

**형상 3**: **본래 습관** 주문 1/2/3단계 시 주는 정신 피해가 170/280/500%까지 증가

**형상 4**: **26개의 2차 반응** 주는 정신 피해가 500%까지 증가

**형상 5**: **본래 습관** 추가로 부여되는 받는 피해 증가 효과가 30%로 변경

## 광상

**발상 1 · 레벨 1**: **연금 용기**(은)는 목표의 HP가 50% 이하일 경우 사용자의 공격×회복 계수의 HP 회복. 목표의 HP가 50%보다 높을 경우 사용자의 공격×회복 계수×120%의 보호막 획득, 2턴간 지속

**발상 1 · 레벨 2**: **본래 습관** 시전 시 자신의 현재 HP 10% 잃음, 목표의 치명타 저항률 30% 감소, 치명타 방어 40% 감소, 2턴간 지속

**발상 1 · 레벨 3**: 아군이 공격받은 후 자신은 추가로 1단계 **연금 용기** 1회 시전(턴마다 최대 2회 발동).

**연금 용기** 시전 시 모든 아군이 현재 HP를 10% 잃음, 목표의 HP가 50% 이하일 경우 추가로 사용자가 잃은 HP 25% 회복

**발상 1 · 레벨 4**: **26개의 2차 반응** 시전 시 자신의 현재 HP를 20% 잃고 추가로 자신이 잃은 HP×150%의 고정 피해를 줌

## 상태

- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **기절**: 행동 불가

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Medicine Pocket | 兔毛手袋 | 兔毛手袋 | メディスンポケット | 메디슨 포켓 |
