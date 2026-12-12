---
title: "릴리아"
description: "릴리아는 현실 피해를 주고 치명타 시 추격 공격을 더하는 6성 천체 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "추격 공격은 바람을 타고가 치명타로 적중할 때만 나가므로 치명타율에 크게 의존한다. 통찰 3은 의지가 주는 치명타율을 두 배로 높인다."
lastVerified: 2026-11-22
aliases:
  - "Lilya"
  - "紅弩箭"
  - "红弩箭"
  - "リーリャ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Lilya.png"
    url: https://reverse1999.fandom.com/wiki/File:Lilya.png
  - title: "이미지 파일, 2023-10-16 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/0/09/Lilya.png/revision/latest?cb=20231016020438
sources:
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: 캐릭터, 스킬, 광상 테이블"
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
  - title: "Reverse: 1999 Wiki (Fandom), Lilya, 판 85416"
    url: https://reverse1999.fandom.com/wiki/Lilya?oldid=85416
  - title: "【重返未来1999】洞悉摆设？红弩箭0塑造全面评测丨定位 技能 组合搭配 操作教学 (Bilibili, 春风满马, 2023-07-24)"
    url: https://www.bilibili.com/video/BV1WX4y1n7ZY/
---

![릴리아 전신 일러스트](/art/characters/lilya.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 6성 |
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 태그 | 공격, 추격 |
| 생일 | 11월 14일 |
| 공명 변조 | [십자형 그룹](/ko/systems/resonance/): 이해, 정성, 불시의 의아함, 희망, 순식간의 광증 |
| 게임 내 추천 의지 | [성 밖의 세상](/ko/psychubes/outside-the-city/), [우레와 같은 박수](/ko/psychubes/thunderous-applause/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [기하학적 기예](/ko/garments/store/), [지연되지 않는 공정](/ko/garments/store/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/lilya/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,345 | 249 | 123 | 99 | 368 |
| 0 | 30 | 2,042 | 378 | 187 | 150 | 368 |
| 1 | 40 | 3,423 | 633 | 313 | 251 | 417 |
| 2 | 50 | 5,105 | 944 | 467 | 374 | 466 |
| 3 | 60 | 6,005 | 1,110 | 549 | 439 | 515 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 바람을 타고

**1단계**: 단일 공격, 160%의 현실 피해를 줌.

치명타 시 80%의 현실 피해 공격

1회 추가, 해당 추격은 추가

행동으로 간주.

**2단계**: 단일 공격, 240%의 현실 피해를 줌.

치명타 시 120%의 현실 피해 공격

1회 추가, 해당 추격은 추가

행동으로 간주.

**3단계**: 단일 공격, 400%의 현실 피해를 줌.

치명타 시 200%의 현실 피해 공격

1회 추가, 해당 추격은 추가

행동으로 간주.

### 흔들리는 벨

**1단계**: 광역 공격, 적군 2명에게 150%의

현실 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 225%의

현실 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 375%의

현실 피해를 줌.

## 최종 술식: 소소한 잔재주

단일 공격, 700%의 현실 피해를 줌.

치명타 시 이번 공격의 흡혈률 15%

증가.

## 계승

**통찰 1 · 차량 통제**: 최종 술식 시전 시 치명타율 20% 증가.

**통찰 2 · 차량 통제Ⅱ**: 전투 진입 시 치명타율 10% 증가.

**통찰 3 · 차량 통제Ⅲ**: 의지 기본 속성 중의 치명타율 증가 효과 100% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 18,000, 천체의 서 낱장 ×6, 부서진 뼛조각 ×6, 투박한 은괴 ×5 |
| 2 | 50 | 톱니 동전 40,000, 천체의 서 두루마리 ×10, 행운의 주문 ×6, 황금 펜듈럼 ×3 |
| 3 | 60 | 톱니 동전 200,000, 천체의 서 전권 ×16, 침대 밑 괴물 ×5, 황금 양털 ×3 |

## 형상

**형상 1**: **소소한 잔재주** 주는 현실 피해가 775%까지 증가

**형상 2**: **흔들리는 벨** 주문 1/2/3단계 시 주는 현실 피해가 165/245/400%까지 증가

**형상 3**: **바람을 타고** 주문 1/2/3단계 시 주는 현실 피해가 180/270/450%까지 증가

**형상 4**: **소소한 잔재주** 치명타 시 흡혈률 증가 효과가 25%로 변경

**형상 5**: **소소한 잔재주** 주는 현실 피해가 850%까지 증가

## 광상

**발상 1 · 레벨 1**: 공격 시 초과된 치명타율이 치명타 피해로 전환. 치명타 발동 후 자신이 \[열렬\] 1스택 획득. 최종 술식 시전 시 \[열렬\] 스택을 전부 소모해 동일한 양의 열정 획득

**발상 1 · 레벨 2**: 추가 행동 치명타 시 \[예의\] 2스택 획득

**발상 1 · 레벨 3**: **흔들리는 벨** 1/2/3단계를 사용해 치명타 발동 시 80%/120%/200%의 현실 피해 공격 1회 추가, 해당 추격은 추가 행동으로 간주

**발상 1 · 레벨 4**: 최종 술식 사용 시 보유한 \[예의\] 1스택당 현실 피해 30% 추가 증가, 최대 15스택 적용

**발상 2 · 레벨 1**: 마법 위력 +5%. 공격 시 초과된 치명타율이 치명타 피해로 전환

**발상 2 · 레벨 2**: 턴 시작 시 \[날카로운 탄알\] 1개 획득. 치명타 시 50% 확률로 \[날카로운 탄알\] 1개 획득

**발상 2 · 레벨 3**: **흔들리는 벨** 1/2/3단계를 사용해 치명타 발동 시 80%/120%/200%의 현실 피해 공격 1회 추가, 해당 추격은 추가 행동으로 간주

**발상 2 · 레벨 4**: 1턴 내 \[날카로운 탄알\]이 2회 발동한 경우, 공격 마법 위력 20% 증가

## 상태

- **열렬**: 최종 술식 시전 시 스택을 전부 소모해 동일한 양의 열정 획득, 최대 2스택 중첩, 해제 불가
- **예의**: 술식 위력 3% 증가(효과 중첩 가능, 최대 100스택 중첩, 해제 불가, 최종 술식 시전 후 소멸).
- **날카로운 탄알**: 명중 시 목표에게 2턴간 치명타 방어 -5% 부여, 최대 2스택 중첩

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Lilya | 红弩箭 | 紅弩箭 | リーリャ | 릴리아 |

## 세부 메커니즘

- 1.1 버전에서 [릴리아](/ko/arcanists/lilya/)의 통찰 효과(차량 통제Ⅰ~Ⅲ)는 속성 화면에 표시되지 않는다.[^1]

[^1]: [【重返未来1999】洞悉摆设？红弩箭0塑造全面评测丨定位 技能 组合搭配 操作教学 (Bilibili, 春风满马, 2023-07-24)](https://www.bilibili.com/video/BV1WX4y1n7ZY/)
