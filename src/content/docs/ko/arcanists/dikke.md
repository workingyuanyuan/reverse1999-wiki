---
title: "디케"
description: "디케는 정신 피해에 고정 피해를 더하고 팀 전체를 치료하는 5성 야수 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "강권은 2단계부터 고정 피해를 더하며, 1단계에서는 평범한 정신 피해 200% 공격이다."
lastVerified: 2026-11-22
aliases:
  - "Dikke"
  - "帕米埃"
  - "パミエ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Dikke.png"
    url: https://reverse1999.fandom.com/wiki/File:Dikke.png
  - title: "이미지 파일, 2023-11-03 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b9/Dikke.png/revision/latest?cb=20231103040402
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
  - title: "Reverse: 1999 Wiki (Fandom), Dikke, 판 84980"
    url: https://reverse1999.fandom.com/wiki/Dikke?oldid=84980
---

![디케 전신 일러스트](/art/characters/dikke.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 야수 |
| 피해 유형 | 정신 |
| 태그 | 치료 |
| 생일 | 10월 10일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [고통의 여정](/ko/psychubes/take-the-hard-journey/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [위로 향한 창끝](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/dikke/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 235 | 106 | 124 | 216 |
| 0 | 30 | 2,097 | 356 | 161 | 188 | 216 |
| 1 | 40 | 3,515 | 596 | 269 | 315 | 244 |
| 2 | 50 | 5,242 | 889 | 401 | 470 | 272 |
| 3 | 60 | 6,167 | 1,046 | 472 | 553 | 300 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 강권

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 200%의 정신 피해를 줌.

자신 공격×50%의 추가 고정 피해를 줌.

**3단계**: 단일 공격, 300%의 정신 피해를 줌.

자신 공격×100%의 추가 고정 피해를 줌.

### 정의

**1단계**: 광역 치료, 모든 아군이 사용자

공격×60%의 HP 회복. 목표의 HP가

50%보다 낮을 경우, 사용자 공격

×30%의 HP 추가 회복.

**2단계**: 광역 치료, 모든 아군이 사용자

공격×90%의 HP 회복. 목표의 HP가

50%보다 낮을 경우, 사용자 공격

×45%의 HP 추가 회복.

**3단계**: 광역 치료, 모든 아군이 사용자

공격×150%의 HP 회복. 목표의 HP가

50%보다 낮을 경우, 사용자 공격

×75%의 HP 추가 회복.

## 최종 술식: 남다른 심판관

단일 공격, 자신의 모든 \[속성 감소\] \[상태 이상\] \[제어\] 해제 후 1턴간 \[면역\] 상태 진입. 목표에게 400%의 정신 피해 부여. 추가로 공격×100%의 고정 피해를 줌

## 계승

**통찰 1 · 정당**: 공격 시 자신의 HP 비율이 목표보다 높을 경우, 공격 15% 증가.

**통찰 2 · 정당Ⅱ**: 전투 진입 시 공격 5% 증가.

**통찰 3 · 정당Ⅲ**: 공격 시 자신의 HP 비율이 목표보다 낮을 경우, 흡혈률 15% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 야수의 서 낱장 ×6, 암염 ×4, 투박한 은괴 ×4 |
| 2 | 50 | 톱니 동전 30,000, 야수의 서 두루마리 ×8, 정체불명의 뼈 ×4, 스마트 버드 ×3 |
| 3 | 60 | 톱니 동전 120,000, 야수의 서 전권 ×12, 백금 점괘판 ×4, 황금 양털 ×2 |

## 형상

**형상 1**: **남다른 심판관** 고정 피해가 사용자 공격×130%까지 증가

**형상 2**: **강권** 주문 1/2/3단계 시 주는 정신 피해가 220/230/350%까지 증가

**형상 3**: **남다른 심판관** 고정 피해가 사용자 공격×170%까지 증가

**형상 4**: **정의** 주문 1/2/3단계 시 회복량이 사용자 공격×70/105/175%의 HP까지 증가

**형상 5**: **남다른 심판관** 고정 피해가 사용자 공격×210%까지 증가

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **면역**: \[속성 감소\] \[상태 이상\] \[제어\]의 영향을 받지 않음.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Dikke | 帕米埃 | 帕米埃 | パミエ | 디케 |
