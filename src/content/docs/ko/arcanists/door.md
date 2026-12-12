---
title: "문"
description: "문은 현실 피해를 주고 자신의 HP를 바쳐 아군에게 보호막과 열정을 주는 2성 지능 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "문의 최종 술식은 자신의 남은 HP를 전부 소모한다. 문은 전장을 떠나고, 다른 아군들이 열정 +2, 보호막, 격려를 얻는다."
lastVerified: 2026-11-22
aliases:
  - "Door"
  - "門"
  - "门"
  - "ドア"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Door.png"
    url: https://reverse1999.fandom.com/wiki/File:Door.png
  - title: "이미지 파일, 2023-11-11 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/36/Door.png/revision/latest?cb=20231111135218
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
  - title: "Reverse: 1999 Wiki (Fandom), Door, 판 88257"
    url: https://reverse1999.fandom.com/wiki/Door?oldid=88257
---

![문 전신 일러스트](/art/characters/door.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 2성 |
| 영감 | 지능 |
| 피해 유형 | 현실 |
| 태그 | 공격, 보조 |
| 생일 | 8월 2일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [自我之鉴](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/door/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,270 | 211 | 110 | 110 | 178 |
| 0 | 30 | 1,927 | 320 | 166 | 166 | 178 |
| 1 | 40 | 3,231 | 536 | 278 | 278 | 201 |
| 2 | 50 | 4,818 | 799 | 414 | 414 | 224 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 깊은 소용돌이

**1단계**: 단일 공격, 200%의 현실 피해를 줌.

**2단계**: 단일 공격, 300%의 현실 피해를 줌.

**3단계**: 단일 공격, 500%의 현실 피해를 줌.

### 집광 렌즈

**1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 375%의

현실 피해를 줌.

## 최종 술식: 파편 속 우주

광역 강화, 모든 HP를 잃고, 다른

아군의 열정 +2, 자신 공격×100%의

보호막 획득, 2턴간 \[격려\] 지속.

## 계승

**통찰 1 · 겸손한 성품**: 퇴장 시 다른 아군의 열정 +1

**통찰 2 · 겸손한 성품Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 암석의 서 낱장 ×1, 천체의 서 낱장 ×1, 덜덜 이빨 ×2 |
| 2 | 50 | 톱니 동전 20,000, 암석의 서 두루마리 ×2, 천체의 서 두루마리 ×2, 고운 소금 ×1, 스마트 버드 ×1 |

## 형상

**형상 1**: **파편 속 우주** 아군에 주는 \[보호막\] 효과가 사용자 공격×150%까지 증가

**형상 2**: **깊은 소용돌이** 주문 1/2/3단계 시 주는 현실 피해가 220/330/550%까지 증가

**형상 3**: **파편 속 우주** 아군에 주는 \[보호막\] 효과가 사용자 공격×200%까지 증가

**형상 4**: **집광 렌즈** 주문 1/2/3단계 시 주는 현실 피해가 165/245/400%까지 증가

**형상 5**: **파편 속 우주** 아군에 주는 \[보호막\] 효과가 사용자 공격×250%까지 증가

## 상태

- **격려**: 턴 시작 시 열정 +1
- **보호막**: 지속시간 동안 피해 1회 방어.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Door | 门 | 門 | ドア | 문 |

## 판본 차이

- 파편 속 우주: 중국 본토 클라이언트에서는 보호막이 문의 공격의 100%이며 문을 제외한 모든 아군에게 주어진다. 글로벌 클라이언트에서는 각 대상의 공격의 100%이며 모든 아군에게 주어진다. 형상 각 단계는 두 클라이언트 모두 문의 공격을 기준으로 한다.
