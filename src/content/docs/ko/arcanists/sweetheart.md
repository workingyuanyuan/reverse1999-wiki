---
title: "마릴린"
description: "마릴린은 현실 피해를 주고 적의 방어를 낮추며 최종 술식으로 기절을 거는 5성 야수 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "바람 한 줄기의 추가 피해는 속성 감소, 상태 이상, 제어 효과 중 하나를 가진 대상에게만 적용된다."
lastVerified: 2026-11-22
aliases:
  - "Sweetheart"
  - "瑪麗蓮"
  - "玛丽莲"
  - "スイートハート"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Sweetheart.png"
    url: https://reverse1999.fandom.com/wiki/File:Sweetheart.png
  - title: "이미지 파일, 2023-10-23 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c2/Sweetheart.png/revision/latest?cb=20231023062517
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
  - title: "Reverse: 1999 Wiki (Fandom), Sweetheart, 판 85062"
    url: https://reverse1999.fandom.com/wiki/Sweetheart?oldid=85062
---

![마릴린 전신 일러스트](/art/characters/sweetheart.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 태그 | 공격, 제어 |
| 생일 | 6월 1일 |
| 공명 변조 | [십자형 그룹](/ko/systems/resonance/): 이해, 정성, 불시의 의아함, 희망, 순식간의 광증 |
| 게임 내 추천 의지 | [오락 지상주의](/ko/psychubes/luxurious-leisure/), [가정 지도사](/ko/psychubes/family-mentor/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [비너스의 전도](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/sweetheart/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 241 | 115 | 92 | 356 |
| 0 | 30 | 1,992 | 367 | 175 | 140 | 356 |
| 1 | 40 | 3,339 | 614 | 292 | 234 | 403 |
| 2 | 50 | 4,979 | 916 | 436 | 348 | 450 |
| 3 | 60 | 5,857 | 1,077 | 512 | 410 | 497 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 불발탄 하나

**1단계**: 단일 공격, 200%의 현실 피해를 줌.

**2단계**: 단일 공격, 300%의 현실 피해를 줌.

**3단계**: 단일 공격, 500%의 현실 피해를 줌.

### 바람 한 줄기

**1단계**: 광역 공격, 적군 2명에게 135%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 30%의

추가 현실 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 200%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 45%의

추가 현실 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 335%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 75%의

추가 현실 피해를 줌.

## 최종 술식: 오늘 밤, 좋은 꿈 하나

단일 공격, 400%의 현실 피해를 줌. 명중 시 대상의 현실 방어, 정신 방어 20%감소, 3턴간 지속. 1턴간 \[기절\] 부여.

## 계승

**통찰 1 · 저음 한 소절**: 공격받을 시 상대에게 \[매료\] 1스택 부여, 2턴간 지속. 이성에게 공격받을 시 \[매료\] 1스택 추가 부여, 2턴간 지속.

**통찰 2 · 저음 한 소절Ⅱ**: 전투 진입 시 치명타율 10% 증가.

**통찰 3 · 저음 한 소절Ⅲ**: 공격 명중 시 목표에게 \[매료\] 1스택 부여, 2턴간 지속. 목표가 이성인 경우, 1스택 추가 부여.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 야수의 서 낱장 ×6, 부서진 뼛조각 ×4, 투박한 은괴 ×4 |
| 2 | 50 | 톱니 동전 30,000, 야수의 서 두루마리 ×8, 행운의 주문 ×6, 황금 펜듈럼 ×2 |
| 3 | 60 | 톱니 동전 120,000, 야수의 서 전권 ×12, 침대 밑 괴물 ×4, 황금 양털 ×2 |

## 형상

**형상 1**: **오늘 밤, 좋은 꿈 하나** 주는 현실 피해가 450%까지 증가, 현실 방어와 정신 방어 감소 효과가 30%로 변경

**형상 2**: **불발탄 하나** 주문 1/2/3단계 시 주는 현실 피해가 220/330/550%까지 증가

**형상 3**: **바람 한 줄기** 주문 1/2/3단계 시 \[속성 감소\] \[상태 이상\] \[제어\] 목표에게 추가 현실 피해가 50/75/125%까지 추가 증가

**형상 4**: **오늘 밤, 좋은 꿈 하나** 주는 현실 피해가 500%까지 증가

**형상 5**: **오늘 밤, 좋은 꿈 하나** 주는 현실 피해가 600%까지 증가

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **기절**: 행동 불가
- **매료**: 마릴린에게 주는 피해 10% 감소(효과 중첩 가능, 스택당 시간 개별 계산)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Sweetheart | 玛丽莲 | 瑪麗蓮 | スイートハート | 마릴린 |
