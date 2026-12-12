---
title: "호러피디아"
description: "호러피디아는 정신 피해를 주고 적의 버프를 벗기는 5성 암석 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "논리적 지침은 2단계부터 버프를 해제하며, 저글링의 추가 피해는 속성 증가나 버프 상태 효과가 없는 대상에게만 더해진다."
lastVerified: 2026-11-22
aliases:
  - "Horropedia"
  - "恐怖通"
  - "ホラーペディア"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Horropedia.png"
    url: https://reverse1999.fandom.com/wiki/File:Horropedia.png
  - title: "이미지 파일, 2023-12-03 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/4/4b/Horropedia.png/revision/latest?cb=20231203043647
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
  - title: "Reverse: 1999 Wiki (Fandom), Horropedia, 판 84994"
    url: https://reverse1999.fandom.com/wiki/Horropedia?oldid=84994
---

![호러피디아 전신 일러스트](/art/characters/horropedia.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 암석 |
| 피해 유형 | 정신 |
| 태그 | 공격, 보조, 해제 |
| 생일 | 1월 3일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-08-17 |
| 글로벌 출시 | 2023-12-28 |
| 의상 | [미친 도사](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/horropedia/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,451 | 230 | 103 | 115 | 229 |
| 0 | 30 | 2,202 | 349 | 157 | 175 | 229 |
| 1 | 40 | 3,691 | 584 | 262 | 292 | 259 |
| 2 | 50 | 5,504 | 871 | 391 | 436 | 289 |
| 3 | 60 | 6,475 | 1,024 | 459 | 512 | 319 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 논리적 지침

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 250%의 정신 피해를 줌.

대상의 모든 \[속성 증가\] \[버프 상태\]

해제.

**3단계**: 단일 공격, 450%의 정신 피해를 줌.

대상의 모든 \[속성 증가\] \[버프 상태\]

해제.

### 저글링

**1단계**: 단일 공격, 160%의 정신 피해를 줌. 목표가 \[속성 증가\] \[버프 상태\] 중이 아닌 경우, 60%의 추가 정신 피해를 줌

**2단계**: 단일 공격, 240%의 정신 피해를 줌. 목표가 \[속성 증가\] \[버프 상태\] 중이 아닌 경우, 90%의 추가 정신 피해를 줌

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 목표가 \[속성 증가\] \[버프 상태\] 중이 아닌 경우, 150%의 추가 정신 피해를 줌

## 최종 술식: 쌍둥이 계략

광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 공격 후 목표에게 \[불안\] 1스택 부여

## 계승

**통찰 1 · 점프 스케어**: 2단계 이상의 \[논리적 지침\] 시전 시 목표의 모든 \[카운터\] 추가 해제

**통찰 2 · 점프 스케어Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

**통찰 3 · 점프 스케어Ⅲ**: 2단계 이상의 주문 시전 시 주는 피해 20% 증가

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 암석의 서 낱장 ×6, 암염 ×4, 투박한 은괴 ×4 |
| 2 | 50 | 톱니 동전 30,000, 암석의 서 두루마리 ×8, 정체불명의 뼈 ×4, 스마트 버드 ×3 |
| 3 | 60 | 톱니 동전 120,000, 암석의 서 전권 ×12, 백금 점괘판 ×4, 황금 양털 ×2 |

## 형상

**형상 1**: **쌍둥이 계략** 주는 정신 피해가 350%까지 증가

**형상 2**: **논리적 지침** 주문 1/2/3단계 시 주는 정신 피해가 220/280/500%까지 증가

**형상 3**: **쌍둥이 계략** 주는 정신 피해가 400%까지 증가

**형상 4**: **저글링** 주문 1/2/3단계 시 주는 정신 피해가 180/270/450%까지 증가

**형상 5**: **쌍둥이 계략** 목표에게 \[불안\] 1스택 추가 부여

## 상태

- **불안**: 받는 정신 피해 25% 증가(적용 후 1스택 감소)
- **카운터**: 지속적인 카운터 상태 부여, 공격받을 시 효과 발동.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Horropedia | 恐怖通 | 恐怖通 | ホラーペディア | 호러피디아 |
