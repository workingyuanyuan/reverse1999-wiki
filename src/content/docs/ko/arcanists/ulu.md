---
title: "울루"
description: "울루는 정신 피해를 주고 연소를 쌓으며 아군 전체를 강화하는 5성 암석 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "최종 술식은 적 전체가 보유한 연소가 합계 15스택 이상일 때만 주는 피해 보너스를 2배로 늘리며, 받는 피해 감소는 15% 그대로 유지된다."
lastVerified: 2026-11-22
aliases:
  - "Ulu"
  - "和平烏魯"
  - "和平乌鲁"
  - "ウル"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Ulu.png"
    url: https://reverse1999.fandom.com/wiki/File:Ulu.png
  - title: "이미지 파일, 2023-12-24 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/38/Ulu.png/revision/latest?cb=20231224053153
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
  - title: "Reverse: 1999 Wiki (Fandom), Ulu, 판 85205"
    url: https://reverse1999.fandom.com/wiki/Ulu?oldid=85205
---

![울루 전신 일러스트](/art/characters/ulu.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 암석 |
| 피해 유형 | 정신 |
| 태그 | 공격, 연소, 보조 |
| 생일 | 1월 12일 |
| 공명 변조 | [T자형 그룹](/ko/systems/resonance/): 이해, 정성, 광분, 격려, 제한 없는 상상 |
| 게임 내 추천 의지 | [두 번째 생명](/ko/psychubes/her-second-life/) |
| 중국 본토 출시 | 2023-11-30 |
| 글로벌 출시 | 2024-04-18 |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/ulu/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,538 | 241 | 129 | 128 | 248 |
| 0 | 30 | 2,334 | 367 | 196 | 194 | 248 |
| 1 | 40 | 3,913 | 614 | 329 | 326 | 281 |
| 2 | 50 | 5,835 | 916 | 490 | 486 | 314 |
| 3 | 60 | 6,864 | 1,077 | 577 | 572 | 347 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 개막식

**1단계**: 단일 공격, 160%의 정신 피해를 줌. 목표가 \[연소\] 상태인 경우 이번 공격의 방어 무시율 25% 증가.

**2단계**: 단일 공격, 240%의 정신 피해를 줌. 목표가 \[연소\] 상태인 경우 이번 공격의 방어 무시율 30% 증가.

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 목표가 \[연소\] 상태인 경우 이번 공격의 방어 무시율 35% 증가.

### 고동치는 마음

**1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌. 공격 후 목표에게 \[연소\] 1스택 부여

**2단계**: 광역 공격, 적군 2명에게 180%의 정신 피해를 줌. 공격 후 목표에게 \[연소\] 2스택 부여

**3단계**: 광역 공격, 적군 2명에게 300%의 정신 피해를 줌. 공격 후 목표에게 \[연소\] 3스택 부여

## 최종 술식: 꺼지지 않는 불, 뜨거운 가슴

광역 강화, 모든 아군이 주는 피해 15% 증가, 받는 피해 15% 감소, 3턴간 지속. 모든 적군이 보유한 총 \[연소\]가 15스택 이상인 경우 피해 효과 2배로 증가.

## 계승

**통찰 1 · 불꽃 숭배**: \[연소\] 상태인 적군 공격 후 모든 아군의 잃은 HP 8% 회복. 턴마다 최대 1회 발동.

**통찰 2 · 불꽃 숭배Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

**통찰 3 · 불꽃 숭배Ⅲ**: 턴 시작 시 모든 적군에게 \[연소\] 3스택 부여.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 암석의 서 낱장 ×6, 암염 ×4, 투박한 은괴 ×4 |
| 2 | 50 | 톱니 동전 30,000, 암석의 서 두루마리 ×8, 정체불명의 뼈 ×4, 스마트 버드 ×3 |
| 3 | 60 | 톱니 동전 120,000, 암석의 서 전권 ×12, 백금 점괘판 ×4, 황금 양털 ×2 |

## 형상

**형상 1**: **개막식** 주문 1/2/3단계 시 주는 정신 피해가 180/270/450%까지 증가.

**형상 2**: **개막식** 주문 1/2/3단계 시 방어 무시율 증가 효과가 30/35/40%로 변경.

**형상 3**: **고동치는 마음** 주문 1/2/3단계 시 주는 정신 피해가 140/210/350%까지 증가.

**형상 4**: **불꽃 숭배** 모든 아군의 회복량이 잃은 HP 10%까지 증가.

**형상 5**: **꺼지지 않는 불, 뜨거운 가슴** 모든 아군의 피해 증가 효과가 20%로 변경.

## 상태

- **연소**: 받는 치료 효과 15% 감소(효과 중첩 불가). 턴 종료 시 보유자의 공격×4%에 해당하는 고정 피해를 줌(효과 중첩 가능, 최대 30스택 중첩. 모든 연소는 \[상태 이상\] 1개로 간주. 적용 후 스택 절반 차감).

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Ulu | 和平乌鲁 | 和平烏魯 | ウル | 울루 |
