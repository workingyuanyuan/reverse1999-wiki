---
title: "클릭"
description: "클릭은 정신 피해를 주고 적에게 시력 상실을 걸며 열정을 빼앗는 5성 영혼 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "최종 술식과 통찰 1 계승으로 얻는 은현은 받는 현실 피해만 50% 줄여 주며, 정신 피해는 막지 못한다."
lastVerified: 2026-11-22
aliases:
  - "Click"
  - "喀嚓喀嚓"
  - "カシャパシャ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Click.png"
    url: https://reverse1999.fandom.com/wiki/File:Click.png
  - title: "이미지 파일, 2023-10-25 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/f7/Click.png/revision/latest?cb=20231025055543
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
  - title: "Reverse: 1999 Wiki (Fandom), Click, 판 89873"
    url: https://reverse1999.fandom.com/wiki/Click?oldid=89873
---

![클릭 전신 일러스트](/art/characters/click.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 태그 | 공격 |
| 생일 | 6월 28일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/click/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,520 | 248 | 126 | 101 | 203 |
| 0 | 30 | 2,307 | 377 | 192 | 154 | 203 |
| 1 | 40 | 3,866 | 632 | 321 | 257 | 230 |
| 2 | 50 | 5,765 | 942 | 478 | 383 | 257 |
| 3 | 60 | 6,783 | 1,108 | 562 | 450 | 284 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 방관자

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[실명\] 상태 부여.

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[실명\] 상태 부여.

### 목격자

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상의 열정 -1

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 명중 시 대상의 열정 -2

## 최종 술식: 값비싼 사진

광역 공격, 모든 적군에게 300%의

정신 피해를 줌. 다른 아군이 \[은현\]

상태 진입, 1턴간 지속.

## 계승

**통찰 1 · 새로운 촬영**: 2턴 시작 시마다 1턴간 \[은현\] 상태 진입.

**통찰 2 · 새로운 촬영Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

**통찰 3 · 새로운 촬영Ⅲ**: 자신이 \[은현\] 상태일 시 방어 무시율 30% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 나무의 서 낱장 ×3, 야수의 서 낱장 ×3, 부서진 뼛조각 ×4, 투박한 은괴 ×4 |
| 2 | 50 | 톱니 동전 30,000, 나무의 서 두루마리 ×4, 야수의 서 두루마리 ×4, 행운의 주문 ×6, 황금 펜듈럼 ×2 |
| 3 | 60 | 톱니 동전 120,000, 나무의 서 전권 ×6, 야수의 서 전권 ×6, 침대 밑 괴물 ×4, 황금 양털 ×2 |

## 형상

**형상 1**: **값비싼 사진** 주는 정신 피해가 350%까지 증가

**형상 2**: **방관자** 주문 1/2/3단계 시 주는 정신 피해가 220/280/450%까지 증가

**형상 3**: **값비싼 사진** 주는 정신 피해가 400%까지 증가

**형상 4**: **목격자** 주문 1/2/3단계 시 주는 정신 피해가 220/280/450%까지 증가

**형상 5**: **값비싼 사진** 주는 정신 피해가 450%까지 증가

## 상태

- **실명**: 단일 공격 시 피해 보너스 -30%
- **은현**: 현실 피해에 공격받을 시 피해 감면 +50%

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Click | 喀嚓喀嚓 | 喀嚓喀嚓 | カシャパシャ | 클릭 |
