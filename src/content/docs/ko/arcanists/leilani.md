---
title: "레일라니"
description: "레일라니는 현실 피해를 주고 아군에게 열정을 주는 3성 야수 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "두 주문의 추가 피해는 조건이 맞을 때만 들어간다. 인사 한마디는 대상에게 속성 감소, 상태 이상, 제어 효과가 있을 때, 자세히 훑어보기는 대상의 HP가 50% 미만일 때다."
lastVerified: 2026-11-22
aliases:
  - "Leilani"
  - "莉拉妮"
  - "レイラニ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Leilani.png"
    url: https://reverse1999.fandom.com/wiki/File:Leilani.png
  - title: "이미지 파일, 2023-11-19 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/9c/Leilani.png/revision/latest?cb=20231119075656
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
  - title: "Reverse: 1999 Wiki (Fandom), Leilani, 판 88265"
    url: https://reverse1999.fandom.com/wiki/Leilani?oldid=88265
---

![레일라니 전신 일러스트](/art/characters/leilani.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 3성 |
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 태그 | 공격, 보조 |
| 생일 | 9월 23일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [두 번째 생명](/ko/psychubes/her-second-life/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [봉우리 순례](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/leilani/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,105 | 234 | 110 | 99 | 176 |
| 0 | 30 | 1,677 | 355 | 166 | 150 | 176 |
| 1 | 40 | 2,811 | 595 | 278 | 252 | 199 |
| 2 | 50 | 4,192 | 887 | 414 | 376 | 222 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 인사 한마디

**1단계**: 단일 공격, 180%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 40%의 추가 현실

피해를 줌.

**2단계**: 단일 공격, 270%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 60%의 추가 현실

피해를 줌.

**3단계**: 단일 공격, 450%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 100%의 추가 현실

피해를 줌.

### 자세히 훑어보기

**1단계**: 단일 공격, 160%의 현실 피해를 줌.

목표의 HP가 50%보다 낮을 경우,

60%의 추가 현실 피해를 줌.

**2단계**: 단일 공격, 240%의 현실 피해를 줌.

목표의 HP가 50%보다 낮을 경우,

90%의 추가 현실 피해를 줌.

**3단계**: 단일 공격, 400%의 현실 피해를 줌.

목표의 HP가 50%보다 낮을 경우,

150%의 추가 현실 피해를 줌.

## 최종 술식: 하와이의 궁도

광역 공격, 모든 적군에게 300%의

현실 피해를 줌. 다른 아군의

열정 +1

## 계승

**통찰 1 · 극강의 사교성**: 전투 진입 시 모든 아군의 열정 +1, 자신은 추가 열정 +1(최대 1회 발동)

**통찰 2 · 극강의 사교성Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 야수의 서 낱장 ×2, 은광석 ×2 |
| 2 | 50 | 톱니 동전 20,000, 야수의 서 두루마리 ×4, 행운의 주문 ×2, 쌍두골 ×2 |

## 형상

**형상 1**: **하와이의 궁도** 열정 1포인트 추가 증가

**형상 2**: **인사 한마디** 목표가 \[속성 감소\] \[상태 이상\] \[제어\] 중인 경우, 추가 현실 피해가 65/95/160%까지 증가

**형상 3**: **하와이의 궁도** 주는 현실 피해가 350%까지 증가

**형상 4**: **자세히 훑어보기** 목표의 현재 HP가 50%보다 낮을 경우, 추가 현실 피해가 85/125/210%까지 증가

**형상 5**: **하와이의 궁도** 주는 현실 피해가 400%까지 증가

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Leilani | 莉拉妮 | 莉拉妮 | レイラニ | 레일라니 |
