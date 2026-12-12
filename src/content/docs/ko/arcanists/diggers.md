---
title: "디거스"
description: "디거스는 정신 피해를 주고 적 하나를 몽마로 잠재우는 5성 나무 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "최종 술식의 몽마는 1턴, 대상에게 이미 속성 감소, 상태 이상, 제어 효과가 있으면 2턴 지속되며, 어떤 공격이든 받으면 깨어난다."
lastVerified: 2026-11-22
aliases:
  - "Diggers"
  - "挖掘藝術"
  - "挖掘艺术"
  - "ディガー"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Diggers.png"
    url: https://reverse1999.fandom.com/wiki/File:Diggers.png
  - title: "이미지 파일, 2023-11-18 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/7/7c/Diggers.png/revision/latest?cb=20231118201945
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
  - title: "Reverse: 1999 Wiki (Fandom), Diggers, 판 84979"
    url: https://reverse1999.fandom.com/wiki/Diggers?oldid=84979
---

![디거스 전신 일러스트](/art/characters/diggers.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 나무 |
| 피해 유형 | 정신 |
| 태그 | 공격, 제어 |
| 생일 | 2월 15일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [무관심](/ko/psychubes/the-loner/) |
| 중국 본토 출시 | 2023-07-06 |
| 글로벌 출시 | 2023-11-23 |
| 의상 | [세 번째 가설](/ko/garments/store/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/diggers/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 235 | 110 | 122 | 203 |
| 0 | 30 | 2,097 | 356 | 168 | 185 | 203 |
| 1 | 40 | 3,515 | 596 | 280 | 310 | 230 |
| 2 | 50 | 5,242 | 889 | 417 | 462 | 257 |
| 3 | 60 | 6,167 | 1,046 | 490 | 543 | 284 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 평화 제일

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 200%의 정신 피해를 줌. 공격 후 목표에게 \[쇠약\] 1스택 부여.

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 공격 후 목표에게 \[쇠약\] 1스택 부여.

### 버블리즘

**1단계**: 광역 약화, 모든 적군의 현실 방어, 정신 방어 15% 감소. 2턴간 지속.

**2단계**: 광역 약화, 모든 적군의 현실 방어, 정신 방어 15% 감소. 2턴간 지속, 또한 대상에게 1턴간 \[공포\] 부여.

**3단계**: 광역 약화, 모든 적군의 현실 방어, 정신 방어 15% 감소. 2턴간 지속, 또한 대상에게 2턴간 \[공포\] 부여.

## 최종 술식: 눈을 감으면 찾아오는 단꿈

단일 공격, 450%의 정신 피해를 줌.

1턴간 대상에게 \[악몽\] 상태 부여,

적군이 \[속성 감소\] \[상태 이상\]

\[제어\]인 경우, 해당 효과는 2턴간

지속.

## 계승

**통찰 1 · 아름다운 퍼레이드**: 전투 진입 시 디거스가(이) 자신 최대 HP×33%의 보호막 획득, 3턴간 지속(최대 1회 발동)

**통찰 2 · 아름다운 퍼레이드Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

**통찰 3 · 아름다운 퍼레이드Ⅲ**: 전투 진입 시 다른 아군도 디거스 최대 HP×33%의 보호막 획득, 3턴간 지속(최대 1회 발동)

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 나무의 서 낱장 ×6, 청소 주문 ×5, 로마 금화 ×3 |
| 2 | 50 | 톱니 동전 30,000, 나무의 서 두루마리 ×8, 액체 전율 ×5, 맨드레이크 절임 ×2 |
| 3 | 60 | 톱니 동전 120,000, 나무의 서 전권 ×12, 유룡의 뼈 표본 ×5, 황금 양털 ×2 |

## 형상

**형상 1**: **눈을 감으면 찾아오는 단꿈** 주는 정신 피해가 500%까지 증가

**형상 2**: **평화 제일** 주문 1/2/3단계 시, 주는 정신 피해가 220%/230%/450%까지 증가

**형상 3**: **눈을 감으면 찾아오는 단꿈** 주는 정신 피해가 550%까지 증가

**형상 4**: **평화 제일** 주문 2/3단계 시, \[쇠약\] 1스택 추가 부여.

**형상 5**: **눈을 감으면 찾아오는 단꿈** 주는 정신 피해가 600%까지 증가

## 상태

- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)
- **공포**: 턴 종료 시 열정 -1
- **악몽**: 행동 불가, 임의 공격을 받은 후 해제.
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Diggers | 挖掘艺术 | 挖掘藝術 | ディガー | 디거스 |
