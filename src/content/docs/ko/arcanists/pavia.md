---
title: "파비아"
description: "파비아는 자신의 HP에 따라 추가 피해를 주며 적 2명에게 정신 피해를 입히는 4성 야수 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "더러운 물건은 파비아의 HP가 50%보다 높을 때만, 불쌍한 사람은 50%보다 낮을 때만 추가 피해를 준다."
lastVerified: 2026-11-22
aliases:
  - "Pavia"
  - "狼群"
  - "パヴィア"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Pavia.png"
    url: https://reverse1999.fandom.com/wiki/File:Pavia.png
  - title: "이미지 파일, 2023-10-31 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/ca/Pavia.png/revision/latest?cb=20231031190110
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
  - title: "Reverse: 1999 Wiki (Fandom), Pavia, 판 88277"
    url: https://reverse1999.fandom.com/wiki/Pavia?oldid=88277
---

![파비아 전신 일러스트](/art/characters/pavia.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 야수 |
| 피해 유형 | 정신 |
| 태그 | 공격 |
| 생일 | 7월 24일 |
| 공명 변조 | [T자형 그룹](/ko/systems/resonance/): 이해, 정성, 광분, 격려, 제한 없는 상상 |
| 게임 내 추천 의지 | [풍족한 식탁](/ko/psychubes/a-satisfied-eater/), [오락 지상주의](/ko/psychubes/luxurious-leisure/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [늑대의 도약](/ko/garments/store/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/pavia/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,064 | 264 | 99 | 83 | 250 |
| 0 | 30 | 1,615 | 401 | 150 | 125 | 250 |
| 1 | 40 | 2,706 | 672 | 252 | 210 | 283 |
| 2 | 50 | 4,035 | 1,002 | 376 | 313 | 316 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 더러운 물건

**1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 높을 경우, 50%의 추가

정신 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 높을 경우, 75%의 추가

정신 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 300%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 높을 경우, 125%의 추가

정신 피해를 줌.

### 불쌍한 사람

**1단계**: 광역 공격, 적군 2명에게 135%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 낮을 경우, 40%의 추가

정신 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 200%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 낮을 경우, 60%의 추가

정신 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 330%의

정신 피해를 줌. 자신의 현재 HP가

50%보다 낮을 경우, 100%의 추가

정신 피해를 줌.

## 최종 술식: 나보다 시끄러운 녀석들

단일 공격, 400%의 정신 피해를 줌.

자신은 3턴간 \[자가 치유\] 상태 진입,

턴 시작 시 잃은 HP의 25% 회복.

## 계승

**통찰 1 · 아주 좋은 일**: 다른 아군이 퇴장할 때마다 주는 피해, 치명타율, 치명타 저항률 10% 증가, 받는 피해 10% 감소.

**통찰 2 · 아주 좋은 일Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 야수의 서 낱장 ×4, 청소 주문 ×4, 정체불명의 뼈 ×2 |
| 2 | 50 | 톱니 동전 25,000, 야수의 서 두루마리 ×8, 액체 전율 ×3, 신성한 은괴 ×2 |

## 형상

**형상 1**: **나보다 시끄러운 녀석들** 주는 정신 피해가 475%까지 증가

**형상 2**: **더러운 물건** 주문 1/2/3단계 시 추가 정신 피해가 65/95/155%까지 증가

**형상 3**: **불쌍한 사람** 주문 1/2/3단계 시 추가 정신 피해가 55/80/130%까지 증가

**형상 4**: **나보다 시끄러운 녀석들** 주는 정신 피해가 550%까지 증가

**형상 5**: **나보다 시끄러운 녀석들** 주는 정신 피해가 600%까지 증가, \[자가 치유\] 상태의 회복량이 사용자가 잃은 HP의 35%까지 증가

## 상태

- **자가 치유**: 턴 시작 시 잃은 HP에 따라 치료.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Pavia | 狼群 | 狼群 | パヴィア | 파비아 |
