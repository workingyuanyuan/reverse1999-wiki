---
title: "크리스탈로"
description: "크리스탈로는 현실 피해를 주고 팀 방어를 올리며 적 방어를 낮추는 4성 암석 영감 서포터다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "새장 속 새는 2단계부터 현실 방어를 낮추며, 1단계에서는 평범한 200% 공격이다."
lastVerified: 2026-11-22
aliases:
  - "Cristallo"
  - "鉛玻璃"
  - "铅玻璃"
  - "クリスタッロ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Cristallo.png"
    url: https://reverse1999.fandom.com/wiki/File:Cristallo.png
  - title: "이미지 파일, 2023-11-04 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8f/Cristallo.png/revision/latest?cb=20231104161833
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
  - title: "Reverse: 1999 Wiki (Fandom), Cristallo, 판 89899"
    url: https://reverse1999.fandom.com/wiki/Cristallo?oldid=89899
---

![크리스탈로 전신 일러스트](/art/characters/cristallo.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 태그 | 보조 |
| 생일 | 12월 30일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [유리창 앞의 꿈](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/cristallo/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,662 | 231 | 77 | 77 | 150 |
| 0 | 30 | 2,523 | 351 | 117 | 117 | 150 |
| 1 | 40 | 4,229 | 588 | 196 | 196 | 170 |
| 2 | 50 | 6,305 | 876 | 292 | 292 | 190 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 새장 속 새

**1단계**: 단일 공격, 200%의 현실 피해를 줌.

**2단계**: 단일 공격, 200%의 현실 피해를 줌. 명중 시 대상의 현실 방어 25% 감소, 2턴간 지속.

**3단계**: 단일 공격, 350%의 현실 피해를 줌. 명중 시 대상의 현실 방어 35% 감소, 3턴간 지속.

### 먼지 없는 꽃

**1단계**: 광역 강화, 모든 아군에게 \[견고\]

1스택 부여. 현실 방어, 정신 방어

10% 증가, 2턴간 지속.

**2단계**: 광역 강화, 모든 아군에게 \[견고\]

1스택 부여. 현실 방어, 정신 방어

15% 증가, 2턴간 지속.

**3단계**: 광역 강화, 모든 아군에게 \[견고\]

1스택 부여. 현실 방어, 정신 방어

20% 증가, 2턴간 지속.

## 최종 술식: 방사선 치료 주의

광역 약화, 모든 적군에게 2턴간

\[중상\] \[방사선 치료\] 상태 부여,

턴 종료 시 사용자 공격×100%의

고정 피해를 받음.

## 계승

**통찰 1 · 기원 페이지**: 공격받은 후 HP 비율이 가장 낮은 다른 아군이 자신 공격×40%의 HP 회복.

**통찰 2 · 기원 페이지Ⅱ**: 전투 진입 시 피해 회복 10% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 암석의 서 낱장 ×4, 부서진 뼛조각 ×2, 액체 전율 ×2 |
| 2 | 50 | 톱니 동전 25,000, 암석의 서 두루마리 ×8, 투박한 은괴 ×5, 맨드레이크 절임 ×2 |

## 형상

**형상 1**: **방사선 치료 주의** 고정 피해가 공격×110%까지 증가

**형상 2**: **새장 속 새** 주문 2/3단계 시 현실 방어 감소 효과가 30/40%로 변경

**형상 3**: **방사선 치료 주의** 고정 피해가 공격×120%까지 증가

**형상 4**: **방사선 치료 주의** 고정 피해가 공격×130%까지 증가

**형상 5**: **방사선 치료 주의** 고정 피해가 공격×140%까지 증가

## 상태

- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **중상**: 받는 치료 효과 -50%
- **방사선 치료**: 피해 감면 -15%, 턴 종료 시 사용자 공격에 따른 고정 피해를 받음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Cristallo | 铅玻璃 | 鉛玻璃 | クリスタッロ | 크리스탈로 |
