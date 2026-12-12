---
title: "이글"
description: "이글은 현실 피해를 주는 4성 나무 영감 마도학자로, 최종 술식은 치명타에 기반한다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "통찰 1의 디버프 약점 감지는 이글이 고르는 대상이 아니라 공격이 가장 높은 적에게 걸리며, 이글이 전장을 떠나면 해제된다."
lastVerified: 2026-11-22
aliases:
  - "Eagle"
  - "小春雀兒"
  - "小春雀儿"
  - "リトルイーグル"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Eagle.png"
    url: https://reverse1999.fandom.com/wiki/File:Eagle.png
  - title: "이미지 파일, 2023-11-12 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8b/Eagle.png/revision/latest?cb=20231112181055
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
  - title: "Reverse: 1999 Wiki (Fandom), Eagle, 판 92909"
    url: https://reverse1999.fandom.com/wiki/Eagle?oldid=92909
---

![이글 전신 일러스트](/art/characters/eagle.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 태그 | 공격 |
| 생일 | 7월 21일 |
| 공명 변조 | [십자형 그룹](/ko/systems/resonance/): 이해, 정성, 불시의 의아함, 희망, 순식간의 광증 |
| 게임 내 추천 의지 | [고독한 걸음](/ko/psychubes/going-along-alone/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [6번째 감각](/ko/garments/events/), [周末探险小队](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/eagle/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 242 | 110 | 77 | 351 |
| 0 | 30 | 1,816 | 368 | 167 | 117 | 351 |
| 1 | 40 | 3,045 | 616 | 280 | 196 | 398 |
| 2 | 50 | 4,540 | 919 | 416 | 292 | 445 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 추억의 시계

**1단계**: 단일 공격, 180%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 이번 공격의

흡혈률 10% 증가, 20%의 추가

현실 피해를 줌.

**2단계**: 단일 공격, 270%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 이번 공격의

흡혈률 10% 증가, 30%의 추가

현실 피해를 줌.

**3단계**: 단일 공격, 450%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 이번 공격의

흡혈률 10% 증가, 50%의 추가

현실 피해를 줌.

### 손가락 렌즈

**1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

**2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

**3단계**: 광역 공격, 적군 2명에게 300%의

현실 피해를 줌. 이번 공격의 방어

무시율 30% 증가.

## 최종 술식: 표상과 현실 사이

단일 공격, 400%의 현실 피해를 줌.

이번 공격의 치명타율 40% 증가,

초과한 치명타율은 치명타 피해로

전환.

## 계승

**통찰 1 · 수련인**: 전투 진입 시 공격이 가장 높은 적군에게 \[약점 감지\] 상태 부여. 퇴장 시 \[약점 감지\] 상태 해제

**통찰 2 · 수련인Ⅱ**: 전투 진입 시 치명타 피해 15% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 나무의 서 낱장 ×4, 암염 ×3, 행운의 주문 ×2 |
| 2 | 50 | 톱니 동전 25,000, 나무의 서 두루마리 ×8, 정체불명의 뼈 ×2, 이빨 상자 ×2 |

## 형상

**형상 1**: **표상과 현실 사이** 치명타율 증가 효과가 70%로 변경

**형상 2**: **추억의 시계** 주문 1/2/3단계 시 목표가 \[속성 감소\] \[상태 이상\] \[제어\]일 시, 이번 공격의 추가 현실 피해가 40/60/100%까지 증가

**형상 3**: **손가락 렌즈** 방어 무시율 증가 효과가 40%로 변경

**형상 4**: **표상과 현실 사이** 치명타율 증가 효과가 100%로 변경

**형상 5**: **추억의 시계** 목표가 \[속성 감소\] \[상태 이상\] \[제어\]일 시, 이번 공격의 흡혈률 증가 효과가 20%로 변경

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **약점 감지**: 현실 방어 -20%, 치명타 방어 -20%

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Eagle | 小春雀儿 | 小春雀兒 | リトルイーグル | 이글 |
