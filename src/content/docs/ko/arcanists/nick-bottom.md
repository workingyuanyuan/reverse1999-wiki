---
title: "닉 보텀"
description: "닉 보텀은 정신 피해를 주고 버프와 보호막으로 아군 하나를 지키는 4성 야수 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "닉 보텀의 최종 술식은 자신의 현재 HP 99%를 소모하며, 주는 보호막은 그가 잃은 HP를 기준으로 계산한다."
lastVerified: 2026-11-22
aliases:
  - "Nick Bottom"
  - "尼克·波頓"
  - "尼克·波顿"
  - "ニック・ボトム"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Nick Bottom.png"
    url: https://reverse1999.fandom.com/wiki/File:Nick_Bottom.png
  - title: "이미지 파일, 2023-11-05 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/e9/Nick_Bottom.png/revision/latest?cb=20231105090934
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
  - title: "Reverse: 1999 Wiki (Fandom), Nick Bottom, 판 88298"
    url: https://reverse1999.fandom.com/wiki/Nick_Bottom?oldid=88298
---

![닉 보텀 전신 일러스트](/art/characters/nick-bottom.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 야수 |
| 피해 유형 | 정신 |
| 태그 | 보조 |
| 생일 | 4월 30일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [멋진 신세계](/ko/psychubes/brave-new-world/), [땅따먹기 게임](/ko/psychubes/hopscotch/), [두 번째 생명](/ko/psychubes/her-second-life/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [‘보텀의 꿈’](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/nick-bottom/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,596 | 200 | 132 | 99 | 175 |
| 0 | 30 | 2,422 | 304 | 201 | 150 | 175 |
| 1 | 40 | 4,059 | 509 | 336 | 252 | 198 |
| 2 | 50 | 6,053 | 759 | 500 | 376 | 221 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 들장미

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상의 열정 -1

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 명중 시 대상의 열정 -2

### 여름 덩굴

**1단계**: 단일 강화, 단일 아군의 현실 방어,

정신 방어 25% 증가, 받는 피해

25% 감소, 2턴간 지속.

**2단계**: 단일 강화, 단일 아군의 현실 방어,

정신 방어 30% 증가, 받는 피해

30% 감소, 2턴간 지속.

**3단계**: 단일 강화, 단일 아군의 현실 방어,

정신 방어 35% 증가, 받는 피해

35% 감소, 3턴간 지속.

## 최종 술식: 숲의 애도사

단일 강화, 현재 HP의 99%를 잃음, 단일 아군의 \[속성 감소\] \[상태 이상\] \[제어\] 해제. 이번에 잃은 HP×100%의 보호막 획득, \[여름날 꿈\] 상태 진입. 3턴간 지속

## 계승

**통찰 1 · 먼지 속**: 퇴장 시 HP 비율이 가장 낮은 다른 아군이 자신 최대 HP의 50% 회복.

**통찰 2 · 먼지 속Ⅱ**: 전투 진입 시 현실 방어, 정신 방어 10% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 야수의 서 낱장 ×4, 덜덜 이빨 ×4, 투박한 은괴 ×2 |
| 2 | 50 | 톱니 동전 25,000, 야수의 서 두루마리 ×8, 고운 소금 ×4, 스마트 버드 ×2 |

## 형상

**형상 1**: **숲의 애도사** 아군에 주는 \[보호막\] 효과가 사용자의 잃은 HP×125%까지 증가

**형상 2**: **들장미** 주문 1/2/3단계 시 주는 정신 피해가 220/280/450%까지 증가

**형상 3**: **여름 덩굴** 주문 1/2/3단계 시 현실 방어, 정신 방어, 피해 감면 증가 효과가 30/35/40%로 변경

**형상 4**: **숲의 애도사** 아군에 주는 \[보호막\] 효과가 사용자의 잃은 HP×150%까지 증가

**형상 5**: **숲의 애도사** 아군에 주는 \[보호막\] 효과가 사용자의 잃은 HP×175%까지 증가

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **여름날 꿈**: \[속성 감소\] \[상태 이상\] \[제어\]의 영향을 받지 않음. 피해 감면 +20%, 턴 시작 시 열정 +1
- **보호막**: 지속시간 동안 피해 1회 방어.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Nick Bottom | 尼克·波顿 | 尼克·波頓 | ニック・ボトム | 닉 보텀 |

## 판본 차이

- 통찰 1: 닉 보텀이 퇴장할 때 중국어 텍스트는 닉 보텀의 최대 HP의 50%로 아군을 회복한다. 글로벌 클라이언트의 영어 텍스트는 그 아군의 최대 HP의 50%를 쓴다.
