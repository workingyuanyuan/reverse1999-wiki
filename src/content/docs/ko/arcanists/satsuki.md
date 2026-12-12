---
title: "사츠키"
description: "사츠키는 정신 피해를 주고 경직을 쌓아 적을 석화시키는 5성 나무 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "경직은 2스택이 되어야 석화로 바뀌고, 석화는 대상이 현실 피해 공격을 받으면 풀리므로 사츠키 자신의 정신 공격으로는 풀리지 않는다."
lastVerified: 2026-11-22
aliases:
  - "Satsuki"
  - "五色月"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Satsuki.png"
    url: https://reverse1999.fandom.com/wiki/File:Satsuki.png
  - title: "이미지 파일, 2023-10-31 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/e9/Satsuki.png/revision/latest?cb=20231031032734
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
  - title: "Reverse: 1999 Wiki (Fandom), Satsuki, 판 85052"
    url: https://reverse1999.fandom.com/wiki/Satsuki?oldid=85052
---

![사츠키 전신 일러스트](/art/characters/satsuki.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 나무 |
| 피해 유형 | 정신 |
| 태그 | 공격, 제어 |
| 생일 | 5월 1일 |
| 공명 변조 | [십자형 그룹](/ko/systems/resonance/): 이해, 정성, 불시의 의아함, 희망, 순식간의 광증 |
| 게임 내 추천 의지 | [밤의 모독자](/ko/psychubes/blasphemer-of-night/), [오락 지상주의](/ko/psychubes/luxurious-leisure/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [실버 로즈](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/satsuki/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 244 | 115 | 92 | 254 |
| 0 | 30 | 2,097 | 370 | 175 | 140 | 254 |
| 1 | 40 | 3,515 | 620 | 292 | 234 | 288 |
| 2 | 50 | 5,242 | 924 | 436 | 348 | 322 |
| 3 | 60 | 6,167 | 1,086 | 512 | 410 | 356 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 묶인 도둑

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 220%의 정신 피해를 줌. 명중 시 대상에게 \[경직\] 1스택 부여.

**3단계**: 단일 공격, 330%의 정신 피해를 줌. 명중 시 대상에게 \[경직\] 2스택 부여.

### 이즈의 무희

**1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

**2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

**3단계**: 광역 공격, 적군 2명에게 300%의

정신 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

## 최종 술식: 걸어가는 사이 지는 벚꽃

단일 공격, 550%의 정신 피해를 줌. 명중 시 대상에게 \[경직\] 2스택 부여.

## 계승

**통찰 1 · 다이쇼 시녀**: 전투 진입 시 모든 적군에게 \[경직\] 1스택 부여(최대 1회 발동). 퇴장 시 공격이 가장 높은 적군에게 2턴간 \[석화\] 부여.

**통찰 2 · 다이쇼 시녀Ⅱ**: 전투 진입 시 방어 무시율 10% 증가.

**통찰 3 · 다이쇼 시녀Ⅲ**: \[경직\] \[석화\] 상태인 적 공격 시 방어 무시율 15% 증가. \[경직\]을 보유한 적에게 공격받을 시 받는 피해 15% 감소.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 나무의 서 낱장 ×6, 덜덜 이빨 ×4, 고운 소금 ×3 |
| 2 | 50 | 톱니 동전 30,000, 나무의 서 두루마리 ×8, 정체불명의 뼈 ×5, 신성한 은괴 ×4 |
| 3 | 60 | 톱니 동전 120,000, 나무의 서 전권 ×12, 미치광이 헛소리 ×5, 선악과 ×2 |

## 형상

**형상 1**: **걸어가는 사이 지는 벚꽃** 주는 정신 피해가 600%까지 증가

**형상 2**: **묶인 도둑** 주문 1/2/3단계 시 주는 정신 피해가 220/250/380%까지 증가

**형상 3**: **걸어가는 사이 지는 벚꽃** 주는 정신 피해가 650%까지 증가

**형상 4**: **이즈의 무희** 방어 무시율 증가 효과가 40%로 변경

**형상 5**: **걸어가는 사이 지는 벚꽃** 주는 정신 피해가 750%까지 증가

## 상태

- **경직**: 2스택 중첩 시 석화로 변경 또는 이미 존재하는 석화 1턴 연장.
- **석화**: 행동 불가, 현실 피해 공격을 받은 후 해제.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Satsuki | 五色月 | 五色月 | 五色月 | 사츠키 |
