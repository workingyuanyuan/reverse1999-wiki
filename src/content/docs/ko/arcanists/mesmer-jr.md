---
title: "메스머 주니어"
description: "메스머 주니어는 정신 피해를 주고 적 버프를 해제하며 마비로 기절시키는 4성 지능 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "자기장 투과는 2단계부터 대상의 속성 증가와 버프 상태 효과를 해제하며, 1단계에서는 피해만 준다."
lastVerified: 2026-11-22
aliases:
  - "Mesmer Jr."
  - "小梅斯梅爾"
  - "小梅斯梅尔"
  - "メスメル・Jr."
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Mesmer Jr..png"
    url: https://reverse1999.fandom.com/wiki/File:Mesmer_Jr..png
  - title: "이미지 파일, 2023-11-18 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/d/da/Mesmer_Jr..png/revision/latest?cb=20231118191921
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
  - title: "Reverse: 1999 Wiki (Fandom), Mesmer Jr., 판 88279"
    url: https://reverse1999.fandom.com/wiki/Mesmer_Jr.?oldid=88279
---

![메스머 주니어 전신 일러스트](/art/characters/mesmer-jr.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 지능 |
| 피해 유형 | 정신 |
| 태그 | 공격, 제어 |
| 생일 | 9월 20일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [마음 속에 남겨진 것](/ko/psychubes/the-severed-and-the-rest/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [휴일](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/mesmer-jr/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 245 | 110 | 132 | 276 |
| 0 | 30 | 1,816 | 371 | 167 | 201 | 276 |
| 1 | 40 | 3,045 | 622 | 280 | 336 | 312 |
| 2 | 50 | 4,540 | 926 | 416 | 500 | 348 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 자기장 투과

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 250%의 정신 피해를 줌.

대상의 모든 \[속성 증가\] \[버프 상태\]

해제.

**3단계**: 단일 공격, 450%의 정신 피해를 줌.

대상의 모든 \[속성 증가\] \[버프 상태\]

해제.

### 억제 손잡이

**1단계**: 광역 강화, 모든 아군의 정신 방어

10% 증가, 2턴간 지속. \[안정\] 1스택

부여.

**2단계**: 광역 강화, 모든 아군의 정신 방어

15% 증가, 2턴간 지속. \[안정\] 1스택

부여.

**3단계**: 광역 강화, 모든 아군의 정신 방어 20% 증가, 2턴간 지속. \[안정\] 2스택 부여

## 최종 술식: 가상 몽유 치료법

광역 공격, 모든 적군에게 200%의 정신 피해를 줌. 명중 시 목표에게 \[마비\] 1스택 부여, 주 목표에게 \[마비\] 1스택 추가 부여.

## 계승

**통찰 1 · 차단제**: 2턴 종료 시마다 HP 비율이 가장 낮은 단일 아군에게 \[안정\] 1스택 부여.

**통찰 2 · 차단제Ⅱ**: 전투 진입 시 현실 방어, 정신 방어 10% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 암석의 서 낱장 ×2, 천체의 서 낱장 ×2, 부서진 뼛조각 ×2, 액체 전율 ×2 |
| 2 | 50 | 톱니 동전 25,000, 암석의 서 두루마리 ×4, 천체의 서 두루마리 ×4, 투박한 은괴 ×5, 맨드레이크 절임 ×2 |

## 형상

**형상 1**: **가상 몽유 치료법** 주는 정신 피해가 225%까지 증가

**형상 2**: **자기장 투과** 주문 1/2/3단계 시 주는 정신 피해가 220/280/500%까지 증가

**형상 3**: **가상 몽유 치료법** 주는 정신 피해가 250%까지 증가

**형상 4**: **가상 몽유 치료법** 주는 정신 피해가 275%까지 증가

**형상 5**: **가상 몽유 치료법** 주는 정신 피해가 325%까지 증가

## 상태

- **안정**: 정신 피해에 공격받을 시 피해 감면 +30%(적용 후 1스택 감소)
- **마비**: 2스택 중첩 시 기절로 변경 또는 이미 존재하는 기절 1턴 연장.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Mesmer Jr. | 小梅斯梅尔 | 小梅斯梅爾 | メスメル・Jr. | 메스머 주니어 |
