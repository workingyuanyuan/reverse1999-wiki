---
title: "리사&루이스"
description: "리사&루이스는 정신 피해를 주고 적을 약화시키며 몽마를 거는 3성 영혼 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "부여하는 상태의 지속 시간을 1턴 늘리는 각인 술식은 격턴마다 발동한다."
lastVerified: 2026-11-22
aliases:
  - "Twins Sleep"
  - "麗莎&路易斯"
  - "丽莎&路易斯"
  - "リサ＆ルイス"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Twins Sleep.png"
    url: https://reverse1999.fandom.com/wiki/File:Twins_Sleep.png
  - title: "이미지 파일, 2023-11-05 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8d/Twins_Sleep.png/revision/latest?cb=20231105090302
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
  - title: "Reverse: 1999 Wiki (Fandom), Twins Sleep, 판 88260"
    url: https://reverse1999.fandom.com/wiki/Twins_Sleep?oldid=88260
---

![리사&루이스 전신 일러스트](/art/characters/twins-sleep.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 3성 |
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 태그 | 보조, 제어 |
| 생일 | 4월 27일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [폰의 승급 왈츠](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/twins-sleep/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,397 | 211 | 115 | 130 | 139 |
| 0 | 30 | 2,120 | 320 | 174 | 198 | 139 |
| 1 | 40 | 3,554 | 536 | 292 | 331 | 157 |
| 2 | 50 | 5,300 | 799 | 435 | 494 | 175 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 전후 협공

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상의 정신 방어 25% 감소, 2턴간 지속.

**3단계**: 단일 공격, 350%의 정신 피해를 줌. 명중 시 대상의 정신 방어 35% 감소, 3턴간 지속.

### 술래잡기

**1단계**: 광역 약화, 모든 적군에게 \[쇠약\]

1스택 부여, 치명타 방어 20% 감소,

2턴간 지속.

**2단계**: 광역 약화, 모든 적군에게 \[쇠약\]

1스택 부여, 치명타 방어 30% 감소,

2턴간 지속.

**3단계**: 광역 약화, 모든 적군에게 \[쇠약\]

2스택 부여, 치명타 방어 40% 감소,

3턴간 지속.

## 최종 술식: 착한 아이는 꿈나라로

단일 공격, 450%의 정신 피해를 줌. 명중 시 대상에게 1턴간 \[악몽\] 상태 부여.

## 계승

**통찰 1 · 쌍둥이 최면**: 1턴 간격으로 \[각인 술식\] 상태 진입, 1턴간 지속.

**통찰 2 · 쌍둥이 최면Ⅱ**: 전투 진입 시 공격 5% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 나무의 서 낱장 ×1, 야수의 서 낱장 ×1, 덜덜 이빨 ×2 |
| 2 | 50 | 톱니 동전 20,000, 나무의 서 두루마리 ×2, 야수의 서 두루마리 ×2, 고운 소금 ×2, 스마트 버드 ×2 |

## 형상

**형상 1**: **착한 아이는 꿈나라로** 주는 정신 피해가 500%까지 증가

**형상 2**: **전후 협공** 주문 1/2/3단계 시 주는 정신 피해가 220/230/400%까지 증가

**형상 3**: **착한 아이는 꿈나라로** 주는 정신 피해가 550%까지 증가

**형상 4**: **술래잡기** 주문 1/2/3단계 시 치명타 방어 감소 효과가 30/40/50%로 변경

**형상 5**: **착한 아이는 꿈나라로** 주는 정신 피해가 600%까지 증가

## 상태

- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)
- **악몽**: 행동 불가, 임의 공격을 받은 후 해제.
- **각인 술식**: 부여한 상태 1턴 연장.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Twins Sleep | 丽莎&路易斯 | 麗莎&路易斯 | リサ＆ルイス | 리사&루이스 |
