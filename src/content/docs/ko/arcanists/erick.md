---
title: "에릭"
description: "에릭은 현실 피해를 주고 최종 술식으로 적 1명의 버프를 해제하는 4성 천체 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "무거운 도끼는 2단계부터 대상의 치명타 저항률과 치명타 방어를 낮추며, 지속 시간은 1턴뿐이다."
lastVerified: 2026-11-22
aliases:
  - "Erick"
  - "埃里克"
  - "エリック"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Erick.png"
    url: https://reverse1999.fandom.com/wiki/File:Erick.png
  - title: "이미지 파일, 2023-05-21 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b6/Erick.png/revision/latest?cb=20230521233555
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
  - title: "Reverse: 1999 Wiki (Fandom), Erick, 판 88302"
    url: https://reverse1999.fandom.com/wiki/Erick?oldid=88302
---

![에릭 전신 일러스트](/art/characters/erick.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 태그 | 공격, 해제 |
| 생일 | 5월 14일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [맹세와 가치](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/erick/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,263 | 242 | 116 | 99 | 200 |
| 0 | 30 | 1,917 | 368 | 176 | 150 | 200 |
| 1 | 40 | 3,214 | 616 | 294 | 252 | 226 |
| 2 | 50 | 4,793 | 919 | 438 | 376 | 252 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 무거운 도끼

**1단계**: 단일 공격, 200%의 현실 피해를 줌.

**2단계**: 단일 공격, 200%의 현실 피해를 줌. 명중 시 대상의 치명타 저항률, 치명타 방어 25% 감소, 1턴간 지속.

**3단계**: 단일 공격, 300%의 현실 피해를 줌. 명중 시 대상의 치명타 저항률, 치명타 방어 30% 감소, 1턴간 지속.

### 목제 용선

**1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

**2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

**3단계**: 광역 공격, 적군 2명에게 300%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

## 최종 술식: 바이킹의 영광

단일 공격, 목표의 \[속성 증가\]

\[버프 상태\] \[카운터\] 해제, 450%의

현실 피해를 줌. 목표에게 1턴간

\[무장 해제\] 부여.

## 계승

**통찰 1 · 개선곡**: 적군 퇴장 시 모든 아군이 주는 피해 10% 증가, 2턴간 지속.

**통찰 2 · 개선곡Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 천체의 서 낱장 ×4, 덜덜 이빨 ×4, 투박한 은괴 ×2 |
| 2 | 50 | 톱니 동전 25,000, 천체의 서 두루마리 ×8, 고운 소금 ×4, 스마트 버드 ×2 |

## 형상

**형상 1**: **바이킹의 영광** 주는 현실 피해가 500%까지 증가

**형상 2**: **무거운 도끼** 주문 1/2/3단계 시 주는 현실 피해가 220/230/350%까지 증가

**형상 3**: **바이킹의 영광** 주는 현실 피해가 550%까지 증가

**형상 4**: **목제 용선** 방어 무시율 증가 효과가 40%로 변경

**형상 5**: **바이킹의 영광** 주는 현실 피해가 600%까지 증가

## 상태

- **카운터**: 지속적인 카운터 상태 부여, 공격받을 시 효과 발동.
- **무장 해제**: 공격 유형 일반 주문 사용 불가.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Erick | 埃里克 | 埃里克 | エリック | 에릭 |
