---
title: "스푸트니크"
description: "스푸트니크는 정신 피해를 주고 카운터로 열정을 빼앗으며 무장 해제와 침묵을 거는 3성 천체 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "공전관성의 추가 피해는 스푸트니크의 HP가 50%를 넘어야 붙는다. 형상 2는 이 기준을 40%로, 형상 4는 30%로 낮춘다."
lastVerified: 2026-11-22
aliases:
  - "Sputnik"
  - "斯普特尼克"
  - "スプートニク"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Sputnik.png"
    url: https://reverse1999.fandom.com/wiki/File:Sputnik.png
  - title: "이미지 파일, 2023-11-11 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/7/7a/Sputnik.png/revision/latest?cb=20231111012045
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
  - title: "Reverse: 1999 Wiki (Fandom), Sputnik, 판 88268"
    url: https://reverse1999.fandom.com/wiki/Sputnik?oldid=88268
---

![스푸트니크 전신 일러스트](/art/characters/sputnik.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 3성 |
| 영감 | 천체 |
| 피해 유형 | 정신 |
| 태그 | 공격, 제어 |
| 생일 | 10월 4일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [끽, 끼긱?!](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/sputnik/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,473 | 200 | 100 | 130 | 162 |
| 0 | 30 | 2,236 | 304 | 152 | 198 | 162 |
| 1 | 40 | 3,748 | 508 | 255 | 331 | 183 |
| 2 | 50 | 5,588 | 758 | 379 | 494 | 204 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 공전관성

**1단계**: 단일 공격, 160%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 높을

경우, 60%의 추가 정신 피해를 줌.

**2단계**: 단일 공격, 240%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 높을

경우, 90%의 추가 정신 피해를 줌.

**3단계**: 단일 공격, 400%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 높을

경우, 150%의 추가 정신 피해를 줌.

### 침묵 관찰

**1단계**: 자신 카운터, 공격받을 시 상대의

열정 -1, 2턴간 지속.

**2단계**: 자신 카운터, 공격받을 시 상대의

열정 -1, 3턴간 지속.

**3단계**: 자신 카운터, 공격받을 시 상대의

열정 -1, 자신의 열정 +1, 3턴간 지속.

## 최종 술식: 비밀유지 서약의 수호자

단일 공격, 350%의 정신 피해를 줌. 명중 시 대상에게 2턴간 \[무장 해제\] \[침묵\] 상태 부여.

## 계승

**통찰 1 · 다시 제자리로**: 자신이 \[카운터\] 중일 시 받는 피해 30% 감소.

**통찰 2 · 다시 제자리로Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 천체의 서 낱장 ×2, 청소 주문 ×2 |
| 2 | 50 | 톱니 동전 20,000, 천체의 서 두루마리 ×4, 액체 전율 ×2, 신성한 은괴 ×2 |

## 형상

**형상 1**: **비밀유지 서약의 수호자** 주는 정신 피해가 400%까지 증가

**형상 2**: **공전관성** 추가 정신 피해 발동 조건이 자신의 HP가 40%보다 높을 경우로 변경

**형상 3**: **비밀유지 서약의 수호자** 주는 정신 피해가 450%까지 증가

**형상 4**: **공전관성** 추가 정신 피해 발동 조건이 자신의 HP가 30%보다 높을 경우로 변경

**형상 5**: **비밀유지 서약의 수호자** 주는 정신 피해가 500%까지 증가

## 상태

- **무장 해제**: 공격 유형 일반 주문 사용 불가.
- **침묵**: 버프, 디버프, 치료, 카운터 유형 일반 주문 사용 불가.
- **카운터**: 지속적인 카운터 상태 부여, 공격받을 시 효과 발동.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Sputnik | 斯普特尼克 | 斯普特尼克 | スプートニク | 스푸트니크 |
