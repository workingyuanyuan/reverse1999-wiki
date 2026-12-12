---
title: "화이트 럼"
description: "화이트 럼은 모든 적에게 현실 피해를 주고 위치를 옮기며 기절시키는 4성 지능 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "화이트 럼의 최종 술식은 탑승 준비로 들어가는 도약 작전 상태에서만 시전할 수 있으며, 시전하면 그 상태가 끝난다."
lastVerified: 2026-11-22
aliases:
  - "White Rum"
  - "白朗姆"
  - "ホワイトラム"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:White Rum.png"
    url: https://reverse1999.fandom.com/wiki/File:White_Rum.png
  - title: "이미지 파일, 2024-11-29 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/0/05/White_Rum.png/revision/latest?cb=20241129181500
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
  - title: "Reverse: 1999 Wiki (Fandom), White Rum, 판 88303"
    url: https://reverse1999.fandom.com/wiki/White_Rum?oldid=88303
---

![화이트 럼 전신 일러스트](/art/characters/white-rum.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 지능 |
| 피해 유형 | 현실 |
| 태그 | 공격, 변위, 제어, 음송 |
| 생일 | 1월 15일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [균형 유지](/ko/psychubes/balance-please/) |
| 중국 본토 출시 | 2024-09-19 |
| 글로벌 출시 | 2025-01-09 |
| 의상 | [우주 항해](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/white-rum/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,330 | 209 | 128 | 121 | 200 |
| 0 | 30 | 2,018 | 318 | 194 | 184 | 200 |
| 1 | 40 | 3,383 | 533 | 325 | 308 | 226 |
| 2 | 50 | 5,045 | 794 | 485 | 459 | 252 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 좌현 발포

**1단계**: 모든 적군에게 80%의 현실 피해를 줌, 이후 자신이 뒤로 1칸 이동

**2단계**: 모든 적군에게 120%의 현실 피해를 줌, 이후 자신이 뒤로 1칸 이동

**3단계**: 모든 적군에게 200%의 현실 피해를 줌, 이후 자신이 뒤로 1칸 이동

### 탑승 준비

**1단계**: 자신 음송, \[도약 작전\] 상태 진입, 이미 \[도약 작전\] 상태인 경우 추가로 열정 1 획득

**2단계**: 자신 음송, \[도약 작전\] 상태 진입, 이미 \[도약 작전\] 상태인 경우 추가로 열정 1 획득

**3단계**: 자신 음송, \[도약 작전\] 상태 진입, 이미 \[도약 작전\] 상태인 경우 추가로 열정 1 획득

## 최종 술식: 바다를 향해? 하늘을 향해!

광역 공격, \[도약 작전\] 상태에서만 시전 가능. 최전방으로 전진, 모든 적군에게 200%의 현실 피해를 주고 1턴간 \[기절\] 상태 부여. 이번 공격이 1칸 전진 시마다 피해 15% 증가, 3칸 이상 전진 시 이번 공격이 기절 내성 50% 무시

## 계승

**통찰 1 · 사략 허가증**: 위치 이동 시 1칸 뒤로 이동 시 자신이 \[격앙\] 1스택 획득, 1칸 앞으로 이동 시 자신이 \[견고\] 1스택 획득

**통찰 2 · 사략 허가증Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 암석의 서 낱장 ×2, 천체의 서 낱장 ×2, 은광석 ×4, 액체 전율 ×2 |
| 2 | 50 | 톱니 동전 25,000, 암석의 서 두루마리 ×4, 천체의 서 두루마리 ×4, 고운 소금 ×3, 쌍두골 ×2 |

## 형상

**형상 1**: **사략 허가증** 1칸 뒤로 이동 시 \[격앙\] 2스택 획득, 1칸 앞으로 이동 시 \[견고\] 2스택 획득

**형상 2**: **바다를 향해? 하늘을 향해!** 1칸 전진 시마다 피해 25% 증가

**형상 3**: **바다를 향해? 하늘을 향해!** 주는 현실 피해가 300%까지 증가

**형상 4**: **바다를 향해? 하늘을 향해!** 3칸 이상 전진 시 이번 공격의 기절 내성 무시가 100%까지 증가

**형상 5**: **좌현 발포** 주문 1/2/3단계 시 주는 현실 피해가 100/150/250%까지 증가

## 상태

- **도약 작전**: 턴 시작 시마다 자동으로 해당 단계 \[좌현 발포\] 1회 시전, 열정 1 획득, 최종 술식 시전 후 해당 상태 해제
- **기절**: 행동 불가
- **격앙**: 공격 시 피해 보너스 +50%(적용 후 1스택 감소)
- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **좌현 발포**: 모든 적군에게 현실 피해를 줌, 자신이 뒤로 1칸 이동

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| White Rum | 白朗姆 | 白朗姆 | ホワイトラム | 화이트 럼 |
