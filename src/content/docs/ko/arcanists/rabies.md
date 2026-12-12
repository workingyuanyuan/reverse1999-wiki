---
title: "레이비스"
description: "레이비스는 현실 피해를 주고 공격한 모든 대상을 중독시키는 4성 나무 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "유행성 광견병 주문은 속성 감소, 상태 이상, 제어 효과 중 하나라도 걸린 대상에게만 추가 피해를 준다."
lastVerified: 2026-11-22
aliases:
  - "Rabies"
  - "愛寵"
  - "爱宠"
  - "レイビーズ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Rabies.png"
    url: https://reverse1999.fandom.com/wiki/File:Rabies.png
  - title: "이미지 파일, 2023-05-22 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/5/55/Rabies.png/revision/latest?cb=20230522023209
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
  - title: "Reverse: 1999 Wiki (Fandom), Rabies, 판 88270"
    url: https://reverse1999.fandom.com/wiki/Rabies?oldid=88270
---

![레이비스 전신 일러스트](/art/characters/rabies.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 태그 | 공격, 중독 |
| 생일 | 12월 14일 |
| 공명 변조 | [T자형 그룹](/ko/systems/resonance/): 이해, 정성, 광분, 격려, 제한 없는 상상 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [우주 유람기](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/rabies/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,529 | 220 | 99 | 99 | 200 |
| 0 | 30 | 2,321 | 334 | 150 | 150 | 200 |
| 1 | 40 | 3,890 | 560 | 252 | 252 | 226 |
| 2 | 50 | 5,801 | 835 | 376 | 376 | 252 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 유행성 광견병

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

### 소란스러운 들판

**1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표의 HP가

50%보다 높을 경우, 50%의

추가 현실 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표의 HP가

50%보다 높을 경우, 75%의

추가 현실 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 300%의

현실 피해를 줌. 목표의 HP가

50%보다 높을 경우, 125%의

추가 현실 피해를 줌.

## 최종 술식: 헌신적인 볏짚 의사

광역 공격, 모든 적군에게 250%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

## 계승

**통찰 1 · 후유증**: 공격 후 목표에게 1턴간 \[중독\] 상태 부여, 턴 종료 시마다 레이비스 공격×30%의 고정 피해를 줌.

**통찰 2 · 후유증Ⅱ**: 전투 진입 시 공격 5% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 나무의 서 낱장 ×4, 은광석 ×4, 고운 소금 ×2 |
| 2 | 50 | 톱니 동전 25,000, 나무의 서 두루마리 ×8, 행운의 주문 ×5, 쌍두골 ×2 |

## 형상

**형상 1**: **헌신적인 볏짚 의사** 주는 현실 피해가 300%까지 증가

**형상 2**: **유행성 광견병** 주문 1/2/3단계 시 목표가 \[속성 감소\] \[상태 이상\] \[제어\] 중인 경우, 주는 현실 피해가 65/95/160%까지 증가

**형상 3**: **헌신적인 볏짚 의사** 이번 공격의 방어 무시율 증가 효과가 40%로 변경

**형상 4**: **소란스러운 들판** 추가 현실 피해를 주는 조건이 목표의 HP가 40%보다 높을 경우로 변경

**형상 5**: **헌신적인 볏짚 의사** 이번 공격의 방어 무시율 증가 효과가 50%로 변경

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Rabies | 爱宠 | 愛寵 | レイビーズ | 레이비스 |
