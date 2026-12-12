---
title: "광대"
description: "광대는 정신 피해를 주고 적 열정을 깎으며 부식으로 반격하는 3성 천체 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "부식은 매 턴 적 남은 HP의 일정 비율만큼 피해를 주지만, 광대 자신 최대 HP의 같은 비율을 넘지 않는다."
lastVerified: 2026-11-22
aliases:
  - "The Fool"
  - "弄臣"
  - "ジェスター"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:The Fool.png"
    url: https://reverse1999.fandom.com/wiki/File:The_Fool.png
  - title: "이미지 파일, 2023-10-22 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/81/The_Fool.png/revision/latest?cb=20231022003331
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
  - title: "Reverse: 1999 Wiki (Fandom), The Fool, 판 88261"
    url: https://reverse1999.fandom.com/wiki/The_Fool?oldid=88261
---

![광대 전신 일러스트](/art/characters/the-fool.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 3성 |
| 영감 | 천체 |
| 피해 유형 | 정신 |
| 태그 | 공격 |
| 생일 | 9월 4일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [멋진 신세계](/ko/psychubes/brave-new-world/), [땅따먹기 게임](/ko/psychubes/hopscotch/), [두 번째 생명](/ko/psychubes/her-second-life/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [그림자 놀이꾼](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/the-fool/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,460 | 198 | 112 | 125 | 151 |
| 0 | 30 | 2,216 | 301 | 169 | 190 | 151 |
| 1 | 40 | 3,715 | 503 | 284 | 318 | 171 |
| 2 | 50 | 5,540 | 750 | 424 | 474 | 191 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 현명한 자

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상의 열정 -1

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 명중 시 대상의 열정 -2

### 우둔한 자

**1단계**: 자신 카운터, 1턴간 \[도발\] 상태 진입.

공격받을 시 상대에게 2턴간 \[부식\]

부여, 턴 종료 시마다 현재 HP

15%의 고정 피해를 받음,

받는 피해는 사용자 최대 HP의

15%를 초과하지 않음.

**2단계**: 자신 카운터, 1턴간 \[도발\] 상태 진입.

공격받을 시 상대에게 2턴간 \[부식\]

부여, 턴 종료 시마다 현재 HP

25%의 고정 피해를 받음,

받는 피해는 사용자 최대 HP의

25%를 초과하지 않음.

**3단계**: 자신 카운터, 1턴간 \[도발\] 상태 진입.

공격받을 시 상대에게 2턴간 \[부식\]

부여, 턴 종료 시마다 현재 HP

35%의 고정 피해를 받음,

받는 피해는 사용자 최대 HP의

35%를 초과하지 않음.

## 최종 술식: 예고 없던 즉흥 공연

광역 공격, 모든 적군에게 250%의 정신 피해를 줌. 명중 시 목표가 \[부식\] 상태인 경우, 1턴 연장.

## 계승

**통찰 1 · 무대인사 전**: 전투 진입 시 \[극의 우둔자\] 상태 진입, 2턴간 지속(최대 1회 발동)

**통찰 2 · 무대인사 전Ⅱ**: 전투 진입 시 현실 방어, 정신 방어 10% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 천체의 서 낱장 ×2, 부서진 뼛조각 ×2 |
| 2 | 50 | 톱니 동전 20,000, 천체의 서 두루마리 ×4, 투박한 은괴 ×2, 맨드레이크 절임 ×2 |

## 형상

**형상 1**: **예고 없던 즉흥 공연** 주는 정신 피해가 280%까지 증가

**형상 2**: **현명한 자** 주문 1/2/3단계 시 주는 정신 피해가 220/280/450%까지 증가

**형상 3**: **우둔한 자** 주문 1/2단계 시 \[부식\] 고정 피해가 현재 HP의 20/30%까지 증가

**형상 4**: **예고 없던 즉흥 공연** 주는 정신 피해가 310%까지 증가

**형상 5**: **예고 없던 즉흥 공연** 주는 정신 피해가 350%까지 증가

## 상태

- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **부식**: 턴 종료 시 현재 HP에 따른 고정 피해를 받음.
- **극의 우둔자**: 피해 감면, 치명타 저항률 +25%

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| The Fool | 弄臣 | 弄臣 | ジェスター | 광대 |
