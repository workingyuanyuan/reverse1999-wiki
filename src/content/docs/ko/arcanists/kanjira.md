---
title: "칸지라"
description: "칸지라는 정신 피해를 주고 적을 중독시키며 세 가지 운세를 순환하는 5성 나무 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "추가 효과는 그 턴에 가진 운세에 따라 달라진다. 비취빛 운세, 진줏빛 운세, 마노빛 운세가 한 턴에 하나씩 차례로 돌아오며 각각 스킬 하나만 강화한다."
lastVerified: 2026-11-22
aliases:
  - "Kanjira"
  - "坎吉拉"
  - "カンジーラ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Kanjira.png"
    url: https://reverse1999.fandom.com/wiki/File:Kanjira.png
  - title: "이미지 파일, 2023-11-18 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/9b/Kanjira.png/revision/latest?cb=20231118210035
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
  - title: "Reverse: 1999 Wiki (Fandom), Kanjira, 판 85005"
    url: https://reverse1999.fandom.com/wiki/Kanjira?oldid=85005
---

![칸지라 전신 일러스트](/art/characters/kanjira.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 나무 |
| 피해 유형 | 정신 |
| 태그 | 공격, 중독, 보조 |
| 생일 | 4월 8일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [무색](/ko/psychubes/her-mournful-face/) |
| 중국 본토 출시 | 2023-09-07 |
| 글로벌 출시 | 2024-01-18 |
| 의상 | [한밤의 손님](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/kanjira/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 237 | 112 | 120 | 196 |
| 0 | 30 | 1,992 | 360 | 169 | 182 | 196 |
| 1 | 40 | 3,339 | 602 | 284 | 304 | 222 |
| 2 | 50 | 4,979 | 897 | 423 | 454 | 248 |
| 3 | 60 | 5,857 | 1,055 | 498 | 534 | 274 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 헤이, 푼기!

**1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌. \[비취빛 운세\] 중일 때 추가로 목표에게 같은 \[중독\] 1회 부여.

**2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌. \[비취빛 운세\] 중일 때 추가로 목표에게 같은 \[중독\] 1회 부여.

**3단계**: 단일 공격, 450%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌. \[비취빛 운세\] 중일 때 추가로 목표에게 같은 \[중독\] 1회 부여.

### 오, 점술!

**1단계**: 단일 공격, 200%의 정신 피해를 줌. \[진줏빛 운세\] 중일 때 추가로 목표에게 \[의식 혼란\] 1스택 부여.

**2단계**: 단일 공격, 300%의 정신 피해를 줌. \[진줏빛 운세\] 중일 때 추가로 목표에게 \[의식 혼란\] 1스택 부여.

**3단계**: 단일 공격, 500%의 정신 피해를 줌. \[진줏빛 운세\] 중일 때 추가로 목표에게 \[의식 혼란\] 1스택 부여.

## 최종 술식: 방랑의 노래와 춤

광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 이번 공격의 술식 위력 10% 증가. \[마노빛 운세\] 중인 경우 술식 위력 추가로 15% 증가.

## 계승

**통찰 1 · 방랑의 학문**: 턴 시작 시 점술 1회 진행. 턴마다 차례로

\[비취빛 운세\] \[진줏빛 운세\] \[마노빛 운세\] 획득

**통찰 2 · 방랑의 학문Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

**통찰 3 · 방랑의 학문Ⅲ**: 목표가 \[상태 이상\] 중일 때, 자신의 술식 위력 10% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 나무의 서 낱장 ×6, 덜덜 이빨 ×4, 고운 소금 ×3 |
| 2 | 50 | 톱니 동전 30,000, 나무의 서 두루마리 ×8, 정체불명의 뼈 ×5, 신성한 은괴 ×4 |
| 3 | 60 | 톱니 동전 120,000, 나무의 서 전권 ×12, 미치광이 헛소리 ×5, 선악과 ×2 |

## 형상

**형상 1**: **방랑의 학문** \[비취빛 운세\] 상태에서 \[헤이, 푼기!\] 시전 시 부여하는 \[중독\] 지속 시간 +1

**형상 2**: **오, 점술!** 주문 1/2/3단계 시 주는 정신 피해가 220/330/550%까지 증가

**형상 3**: **방랑의 학문** \[마노빛 운세\] 상태에서 \[방랑의 노래와 춤\] 시전 시 술식 위력 추가로 15% 증가

**형상 4**: **헤이, 푼기!** 주문 1/2/3단계 시 주는 정신 피해가 170/280/500%까지 증가

**형상 5**: **방랑의 노래와 춤** 주는 정신 피해가 350%까지 증가

## 상태

- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **비취빛 운세**: \[헤이, 푼기!\] 강화(해제 불가)
- **진줏빛 운세**: \[오, 점술!\] 강화(해제 불가)
- **의식 혼란**: 치명타 저항률 -25%(효과 중첩 가능, 스택당 시간 개별 계산)
- **마노빛 운세**: \[방랑의 노래와 춤\] 강화(해제 불가)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Kanjira | 坎吉拉 | 坎吉拉 | カンジーラ | 칸지라 |
