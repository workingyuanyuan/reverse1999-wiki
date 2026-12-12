---
title: "네크롤로지스트"
description: "네크롤로지스트는 정신 피해를 주고 적의 버프를 지우며 아군을 지키는 5성 암석 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "네크롤로지스트의 최종 술식은 기도의 말과 주는 피해 증가를 다른 아군에게만 준다. 자신은 통찰 1로 전투에 들어갈 때 한 번만 기도의 말을 얻는다."
lastVerified: 2026-11-22
aliases:
  - "Necrologist"
  - "訃告人"
  - "讣告人"
  - "ネクロ・ロギスト"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Necrologist.png"
    url: https://reverse1999.fandom.com/wiki/File:Necrologist.png
  - title: "이미지 파일, 2023-10-30 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/ec/Necrologist.png/revision/latest?cb=20231030211921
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
  - title: "Reverse: 1999 Wiki (Fandom), Necrologist, 판 85035"
    url: https://reverse1999.fandom.com/wiki/Necrologist?oldid=85035
---

![네크롤로지스트 전신 일러스트](/art/characters/necrologist.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 암석 |
| 피해 유형 | 정신 |
| 태그 | 공격, 해제 |
| 생일 | 11월 2일 |
| 공명 변조 | [T자형 그룹](/ko/systems/resonance/): 이해, 정성, 광분, 격려, 제한 없는 상상 |
| 게임 내 추천 의지 | [두 번째 생명](/ko/psychubes/her-second-life/), [사라진 비문](/ko/psychubes/faded-epitaphs/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [끝이 없는 항해](/ko/garments/store/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/necrologist/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,326 | 244 | 92 | 129 | 254 |
| 0 | 30 | 2,013 | 370 | 140 | 195 | 254 |
| 1 | 40 | 3,374 | 620 | 234 | 327 | 288 |
| 2 | 50 | 5,031 | 924 | 348 | 488 | 322 |
| 3 | 60 | 5,919 | 1,086 | 410 | 574 | 356 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 적절한 작별

**1단계**: 단일 공격, 160%의 정신 피해를 줌.

이번 공격의 방어 무시율 30% 증가.

**2단계**: 단일 공격, 240%의 정신 피해를 줌.

이번 공격의 방어 무시율 30% 증가.

**3단계**: 단일 공격, 400%의 정신 피해를 줌.

이번 공격의 방어 무시율 30% 증가.

### 관과의 동행

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 250%의 정신 피해를 줌.

대상의 모든 \[속성 증가\] \[버프 상태\]

해제.

**3단계**: 단일 공격, 450%의 정신 피해를 줌.

대상의 모든 \[속성 증가\] \[버프 상태\]

해제.

## 최종 술식: 사자의 속삭임

광역 강화, 다른 아군에게

\[기도의 말\] 1스택 부여, 주는 피해

30% 증가, 3턴간 지속. 목표가 이미

\[기도의 말\]을 보유한 경우, 사용자

공격×100%의 HP 즉시 회복.

## 계승

**통찰 1 · 솔개 꼬리**: 전투 진입 시 자신은 \[기도의 말\] 상태 진입(최대 1회 발동)

**통찰 2 · 솔개 꼬리Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

**통찰 3 · 솔개 꼬리Ⅲ**: 아군의 \[기도의 말\]이 소멸 시마다 자신 공격×50%의 HP 회복.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 암석의 서 낱장 ×6, 은광석 ×5, 행운의 주문 ×4 |
| 2 | 50 | 톱니 동전 30,000, 암석의 서 두루마리 ×8, 로마 금화 ×3, 이빨 상자 ×2 |
| 3 | 60 | 톱니 동전 120,000, 암석의 서 전권 ×12, 썩지 않는 원숭이 손 ×5, 미스틸테인 ×2 |

## 형상

**형상 1**: **사자의 속삭임** 다른 아군이 주는 피해 증가 효과가 40%로 변경

**형상 2**: **적절한 작별** 방어 무시율 증가 효과가 40%로 변경

**형상 3**: **사자의 속삭임** 시전 후 목표가 이미 \[기도의 말\]을 보유한 경우, 회복량이 사용자 공격×150%의 HP까지 증가

**형상 4**: **관과의 동행** 주문 1/2/3단계 시 주는 정신 피해가 220/280/500%까지 증가

**형상 5**: **사자의 속삭임** 다른 아군이 주는 피해 증가 효과가 50%로 변경

## 상태

- **기도의 말**: 치명적인 공격을 받아도 퇴장하지 않고, 사용자 공격×100%의 HP 회복(적용 후 소멸, 중첩 불가)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Necrologist | 讣告人 | 訃告人 | ネクロ・ロギスト | 네크롤로지스트 |

## 판본 차이

- 통찰 3: 글로벌 클라이언트의 영어 텍스트는 기도의 말이 해제(dispelled)될 때 회복한다고 쓰고, 중국어·일본어·한국어 텍스트는 기도의 말이 사라질 때 회복한다고 쓴다.
