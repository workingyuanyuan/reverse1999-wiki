---
title: "멜라니아"
description: "멜라니아는 정신 피해를 주고 열정을 훔치며 술식 위력을 쌓는 6성 야수 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "빈틈 급습은 최종 술식으로 얻는 신의 솜씨를 보유한 동안에만 열정을 훔치며, 강화된 주문을 쓸 때마다 1스택이 소모된다."
lastVerified: 2026-11-22
aliases:
  - "Melania"
  - "梅蘭妮"
  - "梅兰妮"
  - "メラニア"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Melania.png"
    url: https://reverse1999.fandom.com/wiki/File:Melania.png
  - title: "이미지 파일, 2023-10-25 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b2/Melania.png/revision/latest?cb=20231025110155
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
  - title: "Reverse: 1999 Wiki (Fandom), Melania, 판 85022"
    url: https://reverse1999.fandom.com/wiki/Melania?oldid=85022
  - title: "莫莉德尔机制测试 (NGA, 欧米嘉·风焰, 2025-06-05)"
    url: https://bbs.nga.cn/read.php?tid=44267557
---

![멜라니아 전신 일러스트](/art/characters/melania.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 6성 |
| 영감 | 야수 |
| 피해 유형 | 정신 |
| 태그 | 공격 |
| 생일 | 3월 20일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [오락 지상주의](/ko/psychubes/luxurious-leisure/), [헤아릴 수 있는 마음](/ko/psychubes/the-carat-of-a-heart/), [가정 지도사](/ko/psychubes/family-mentor/) |
| 중국 본토 출시 | 2023-06-15 |
| 글로벌 출시 | 2023-11-09 |
| 의상 | [이토록 상서로운 밤](/ko/garments/store/), [레드&화이트](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/melania/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,390 | 254 | 128 | 128 | 245 |
| 0 | 30 | 2,109 | 385 | 194 | 194 | 245 |
| 1 | 40 | 3,536 | 646 | 326 | 326 | 277 |
| 2 | 50 | 5,273 | 963 | 486 | 486 | 309 |
| 3 | 60 | 6,204 | 1,133 | 572 | 572 | 341 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 빈틈 급습

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

\[신의 솜씨\] 상태인 경우,

열정 1포인트 강탈.

**2단계**: 단일 공격, 250%의 정신 피해를 줌. 명중 시 대상의 열정 -1. \[신의 솜씨\] 상태인 경우, 명중 시 추가로 열정 1 강탈.

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 자신 열정 +1, 명중 시 대상의 열정 -1. \[신의 솜씨\] 상태인 경우, 명중 시 추가로 열정 1 강탈.

### 생쥐 폭탄

**1단계**: 광역 공격, 적군 2명에게 120%의

정신 피해를 줌. 이번 공격의 흡혈률

20% 증가. \[신의 솜씨\] 상태인 경우,

자신의 열정 +1, 흡혈률 30% 추가

증가.

**2단계**: 광역 공격, 적군 2명에게 180%의

정신 피해를 줌. 이번 공격의 흡혈률

20% 증가. \[신의 솜씨\] 상태인 경우,

자신의 열정 +1, 흡혈률 30% 추가

증가.

**3단계**: 광역 공격, 적군 2명에게 300%의

정신 피해를 줌. 이번 공격의 흡혈률

20% 증가. \[신의 솜씨\] 상태인 경우,

자신의 열정 +1, 흡혈률 30% 추가

증가.

## 최종 술식: 황당한 목격 증언

단일 공격, 650%의 정신 피해를 줌. 자신에게 \[신의 솜씨\] 1스택 부여

## 계승

**통찰 1 · 우등생**: 최종 술식 시전 후마다 자신에게 \[정해진 계획\] 1스택 부여.

**통찰 2 · 우등생Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

**통찰 3 · 우등생Ⅲ**: 최종 술식 시전 후 자신에게 \[정해진 계획\] 1스택 추가 부여.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 18,000, 야수의 서 낱장 ×6, 덜덜 이빨 ×5, 정체불명의 뼈 ×5 |
| 2 | 50 | 톱니 동전 40,000, 야수의 서 두루마리 ×10, 고운 소금 ×5, 신성한 은괴 ×5 |
| 3 | 60 | 톱니 동전 200,000, 야수의 서 전권 ×16, 미치광이 헛소리 ×8, 선악과 ×3 |

## 형상

**형상 1**: **황당한 목격 증언** 주는 정신 피해가 725%까지 증가

**형상 2**: **황당한 목격 증언** \[신의 솜씨\] 1스택 추가 획득

**형상 3**: **빈틈 급습** 주문 1/2/3단계 시 주는 정신 피해가 220/280/450%까지 증가

**형상 4**: **생쥐 폭탄** 주문 1/2/3단계 시 주는 정신 피해가 135/200/325%까지 증가

**형상 5**: **황당한 목격 증언** 주는 정신 피해가 800%까지 증가

## 광상

**발상 1 · 레벨 1**: 직접 공격 후 목표에게 \[열정 추출\] 1스택 부여

**발상 1 · 레벨 2**: **우등생** 효과 강화: \[정해진 계획\]이 모든 아군에게 부여로 변경. 추가 효과: 최종 술식의 치명타율 및 치명타 피해 6% 증가

**발상 1 · 레벨 3**: **황당한 목격 증언** 효과 강화: 보유한 \[정해진 계획\] 1스택당 추가로 50%의 정신 피해를 줌

**발상 1 · 레벨 4**: 전투 진입 시 자신의 열정 +5. 모든 아군의 초과한 열정 임시로 저장, 턴 종료 시 해당 캐릭터의 열정이 비면 보충, 캐릭터당 열정 최대 5 저장

## 상태

- **신의 솜씨**: 멜라니아의 다음 주문이 강화(적용 후 1스택 감소)
- **정해진 계획**: 술식 위력 12% 증가(최대 6스택 중첩, 해제 불가)
- **열정 추출**: 공격받은 후 공격자는 열정 1 획득(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Melania | 梅兰妮 | 梅蘭妮 | メラニア | 멜라니아 |

## 세부 메커니즘

- 2.8 버전에서 [레콜레타](/ko/arcanists/recoleta/)의 허상의 이야기책으로 시전된 멜라니아의 최종 술식은 광상 발상 1이 요구하는 직접 공격으로 계산되지 않아 열정 추출을 부여하지 않는다.[^1]

[^1]: [莫莉德尔机制测试 (NGA, 欧米嘉·风焰, 2025-06-05)](https://bbs.nga.cn/read.php?tid=44267557)
