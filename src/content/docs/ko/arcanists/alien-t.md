---
title: "에일리언 T"
description: "에일리언 T는 현실 피해를 주며 적을 도발하고 무장 해제와 침묵을 거는 3성 천체 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "붙잡힌 사람의 추가 피해는 HP가 50% 초과인 대상에게만 들어가며, 형상 2와 4에서 그 기준이 40%와 30%로 낮아진다."
lastVerified: 2026-11-22
aliases:
  - "aliEn T"
  - "星之眼"
  - "ギベオンズアイ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:aliEn T.png"
    url: https://reverse1999.fandom.com/wiki/File:aliEn_T.png
  - title: "이미지 파일, 2023-11-11 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/4/4f/AliEn_T.png/revision/latest?cb=20231111141405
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
  - title: "Reverse: 1999 Wiki (Fandom), AliEn T, 판 88267"
    url: https://reverse1999.fandom.com/wiki/AliEn_T?oldid=88267
---

![에일리언 T 전신 일러스트](/art/characters/alien-t.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 3성 |
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 태그 | 공격, 제어 |
| 생일 | 7월 10일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/alien-t/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,562 | 190 | 125 | 94 | 174 |
| 0 | 30 | 2,370 | 288 | 190 | 143 | 174 |
| 1 | 40 | 3,974 | 482 | 318 | 238 | 197 |
| 2 | 50 | 5,926 | 719 | 474 | 355 | 220 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 붙잡힌 사람

**1단계**: 단일 공격, 160%의 현실 피해를 줌.

목표의 HP가 50%보다 높을 경우,

60%의 추가 현실 피해를 줌.

**2단계**: 단일 공격, 240%의 현실 피해를 줌.

목표의 HP가 50%보다 높을 경우,

90%의 추가 현실 피해를 줌.

**3단계**: 단일 공격, 400%의 현실 피해를 줌.

목표의 HP가 50%보다 높을 경우,

150%의 추가 현실 피해를 줌.

### 악의 없는 사람

**1단계**: 자신 카운터, \[도발\] 상태 진입,

받는 피해 40% 감소. 1턴간 지속.

**2단계**: 자신 카운터, \[도발\] 상태 진입,

받는 피해 40% 감소. 2턴간 지속.

**3단계**: 자신 카운터, \[도발\] 상태 진입,

받는 피해 60% 감소. 3턴간 지속.

## 최종 술식: 스타 퓨처 워즈·프롤로그

광역 공격, 모든 적군에게 200%의 현실 피해를 줌. 명중 시 대상에게 1턴간 \[무장 해제\] \[침묵\] 상태 부여.

## 계승

**통찰 1 · 신경 쓰지 마!**: 전투 진입 시 \[도발\] 상태 진입, 동시에 에일리언 T 현실 방어×300%의 보호막 획득, 2턴간 지속(최대 1회 발동)

**통찰 2 · 신경 쓰지 마!Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 천체의 서 낱장 ×2, 청소 주문 ×2 |
| 2 | 50 | 톱니 동전 20,000, 천체의 서 두루마리 ×4, 액체 전율 ×2, 신성한 은괴 ×2 |

## 형상

**형상 1**: **스타 퓨처 워즈·프롤로그** 주는 현실 피해가 230%까지 증가

**형상 2**: **붙잡힌 사람** 추가 현실 피해를 주는 조건이 목표의 HP가 40%보다 높을 경우로 변경

**형상 3**: **스타 퓨처 워즈·프롤로그** 주는 현실 피해가 270%까지 증가

**형상 4**: **붙잡힌 사람** 추가 현실 피해를 주는 조건이 목표의 HP가 30%보다 높을 경우로 변경

**형상 5**: **스타 퓨처 워즈·프롤로그** 주는 현실 피해가 300%까지 증가

## 상태

- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **무장 해제**: 공격 유형 일반 주문 사용 불가.
- **침묵**: 버프, 디버프, 치료, 카운터 유형 일반 주문 사용 불가.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| aliEn T | 星之眼 | 星之眼 | ギベオンズアイ | 에일리언 T |
