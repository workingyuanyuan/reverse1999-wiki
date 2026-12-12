---
title: "베이비 블루"
description: "베이비 블루는 정신 피해를 주고 적을 약화시키며 몽마를 거는 5성 천체 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "베이비 블루의 최종 술식은 속성 감소, 상태 이상, 제어 효과가 이미 걸린 적에게만 몽마를 건다."
lastVerified: 2026-11-22
aliases:
  - "Baby Blue"
  - "嬰兒藍"
  - "婴儿蓝"
  - "ベビーブルー"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Baby Blue.png"
    url: https://reverse1999.fandom.com/wiki/File:Baby_Blue.png
  - title: "이미지 파일, 2023-10-22 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c6/Baby_Blue.png/revision/latest?cb=20231022043712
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
  - title: "Reverse: 1999 Wiki (Fandom), Baby Blue, 판 84954"
    url: https://reverse1999.fandom.com/wiki/Baby_Blue?oldid=84954
---

![베이비 블루 전신 일러스트](/art/characters/baby-blue.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 천체 |
| 피해 유형 | 정신 |
| 태그 | 공격, 보조, 제어 |
| 생일 | 3월 14일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [멋진 신세계](/ko/psychubes/brave-new-world/), [땅따먹기 게임](/ko/psychubes/hopscotch/), [두 번째 생명](/ko/psychubes/her-second-life/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [산 위의 참새](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/baby-blue/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,603 | 214 | 112 | 138 | 127 |
| 0 | 30 | 2,432 | 325 | 169 | 209 | 127 |
| 1 | 40 | 4,077 | 544 | 284 | 351 | 144 |
| 2 | 50 | 6,080 | 810 | 423 | 523 | 161 |
| 3 | 60 | 7,152 | 953 | 498 | 615 | 178 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 소꿉놀이

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상의 정신 방어 25% 감소, 2턴간 지속.

**3단계**: 단일 공격, 350%의 정신 피해를 줌. 명중 시 대상의 정신 방어 35% 감소, 3턴간 지속.

### 기침약

**1단계**: 광역 약화, 모든 적군이 주는 피해

15% 감소, 받는 피해 15% 증가.

2턴간 지속.

**2단계**: 광역 약화, 모든 적군이 주는 피해

20% 감소, 받는 피해 20% 증가.

2턴간 지속.

**3단계**: 광역 약화, 모든 적군이 주는 피해

25% 감소, 받는 피해 25% 증가.

3턴간 지속.

## 최종 술식: 친구와 다과회

광역 공격, 모든 적군에게 250%의

정신 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 1턴간

\[악몽\] 상태 부여.

## 계승

**통찰 1 · 건드리지 마**: 정신 피해 공격을 받을 시 받는 피해 20% 감소, 치명타 방어 20% 증가.

**통찰 2 · 건드리지 마Ⅱ**: 전투 진입 시 치명타 저항률 10% 증가.

**통찰 3 · 건드리지 마Ⅲ**: 정신 피해를 받을 시 상대에게 \[원더랜드 손님\] 1스택 부여, 2턴간 지속.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 천체의 서 낱장 ×6, 은광석 ×5, 행운의 주문 ×4 |
| 2 | 50 | 톱니 동전 30,000, 천체의 서 두루마리 ×8, 로마 금화 ×3, 이빨 상자 ×2 |
| 3 | 60 | 톱니 동전 120,000, 천체의 서 전권 ×12, 썩지 않는 원숭이 손 ×5, 미스틸테인 ×2 |

## 형상

**형상 1**: **친구와 다과회** 주는 정신 피해가 350%까지 증가

**형상 2**: **소꿉놀이** 주문 1/2/3단계 시 주는 정신 피해가 220/230/400%까지 증가

**형상 3**: **친구와 다과회** 주는 정신 피해가 400%까지 증가

**형상 4**: **친구와 다과회** 주는 정신 피해가 450%까지 증가

**형상 5**: **기침약** 주문 2/3단계 시 받는 피해 증가 효과가 25/30%로 변경

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **악몽**: 행동 불가, 임의 공격을 받은 후 해제.
- **원더랜드 손님**: 피해 보너스 -10%(효과 중첩 가능, 스택당 시간 개별 계산)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Baby Blue | 婴儿蓝 | 嬰兒藍 | ベビーブルー | 베이비 블루 |
