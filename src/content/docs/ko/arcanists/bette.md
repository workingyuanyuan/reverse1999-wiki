---
title: "베티"
description: "베티는 현실 피해를 주고 아군 하나에게 보호막을 걸며 그 주문의 단계를 올리는 3성 암석 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "캐스팅 때마다는 대상으로 고른 아군 하나에게만 보호막을 건다. 보호막은 베티 공격의 100%이며, 형상 5에서 250%가 된다."
lastVerified: 2026-11-22
aliases:
  - "Bette"
  - "貝蒂"
  - "贝蒂"
  - "ベティ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Bette.png"
    url: https://reverse1999.fandom.com/wiki/File:Bette.png
  - title: "이미지 파일, 2023-11-11 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/0/0d/Bette.png/revision/latest?cb=20231111164507
sources:
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: 캐릭터와 스킬 테이블"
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
  - title: "Reverse: 1999 Wiki (Fandom), Bette, 판 88263"
    url: https://reverse1999.fandom.com/wiki/Bette?oldid=88263
---

![베티 전신 일러스트](/art/characters/bette.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 3성 |
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 태그 | 보호막, 보조 |
| 생일 | 6월 22일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [장면 메모](/ko/psychubes/off-the-scene/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [프레임을 채우는 삶](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/bette/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,244 | 211 | 130 | 99 | 185 |
| 0 | 30 | 1,889 | 320 | 198 | 150 | 185 |
| 1 | 40 | 3,166 | 536 | 331 | 252 | 209 |
| 2 | 50 | 4,720 | 799 | 494 | 376 | 233 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 클래식 장면

**1단계**: 단일 공격, 160%의 현실 피해를 줌.

이번 공격의 방어 무시율 30% 증가.

**2단계**: 단일 공격, 240%의 현실 피해를 줌.

이번 공격의 방어 무시율 30% 증가.

**3단계**: 단일 공격, 400%의 현실 피해를 줌.

이번 공격의 방어 무시율 30% 증가.

### 충분한 분량

**1단계**: 단일 강화, 단일 아군의 현실 방어,

정신 방어 25% 증가, 받는 피해

25% 감소, 2턴간 지속.

**2단계**: 단일 강화, 단일 아군의 현실 방어,

정신 방어 30% 증가, 받는 피해

30% 감소, 2턴간 지속.

**3단계**: 단일 강화, 단일 아군의 현실 방어,

정신 방어 35% 증가, 받는 피해

35% 감소, 3턴간 지속.

## 최종 술식: 캐스팅 때마다

단일 강화, 아군 목표가 사용자

공격×100의 \[보호막\] 획득,

\[주문 강화Ⅱ\] 상태 진입, 2턴간 지속.

## 계승

**통찰 1 · 동기부여**: 최종 술식 사용 후 열정이 가장 낮은 아군의 열정 +1

**통찰 2 · 동기부여Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 암석의 서 낱장 ×2, 암염 ×2 |
| 2 | 50 | 톱니 동전 20,000, 암석의 서 두루마리 ×4, 정체불명의 뼈 ×2, 이빨 상자 ×2 |

## 형상

**형상 1**: **캐스팅 때마다** 단일 아군에 주는 \[보호막\] 효과가 사용자 공격×130%까지 증가

**형상 2**: **클래식 장면** 방어 무시율 증가 효과가 40%로 변경

**형상 3**: **캐스팅 때마다** 단일 아군에 주는 \[보호막\] 효과가 사용자 공격×160%까지 증가

**형상 4**: **캐스팅 때마다** 단일 아군에 주는 \[보호막\] 효과가 사용자 공격×200%까지 증가

**형상 5**: **캐스팅 때마다** 단일 아군에 주는 \[보호막\] 효과가 사용자 공격×250%까지 증가

## 상태

- **보호막**: 지속시간 동안 피해 1회 방어.
- **주문 강화Ⅱ**: 턴 시작 시 랜덤 2장의 주문 단계 +1

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Bette | 贝蒂 | 貝蒂 | ベティ | 베티 |
