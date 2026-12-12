---
title: "콘블룸"
description: "콘블룸은 현실 피해를 주고 모든 적을 약화시키며 최종 술식을 봉인하는 5성 나무 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "콘블룸의 최종 술식은 대상을 3턴 동안 봉인하며, 봉인에 면역인 대상은 대신 열정을 2 잃는다."
lastVerified: 2026-11-22
aliases:
  - "Bkornblume"
  - "柏林以東"
  - "柏林以东"
  - "コーンブルメ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Bkornblume.png"
    url: https://reverse1999.fandom.com/wiki/File:Bkornblume.png
  - title: "이미지 파일, 2023-10-25 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/a/ac/Bkornblume.png/revision/latest?cb=20231025015231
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
  - title: "Reverse: 1999 Wiki (Fandom), Bkornblume, 판 98564"
    url: https://reverse1999.fandom.com/wiki/Bkornblume?oldid=98564
  - title: "【重返未来1999】夜色陷阱？洁西卡0塑造全面评测丨共鸣 技能 组合搭配 培养建议 (Bilibili, 春风满马, 2023-08-17)"
    url: https://www.bilibili.com/video/BV19N411q7LB/
---

![콘블룸 전신 일러스트](/art/characters/bkornblume.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 태그 | 공격, 보조, 제어 |
| 생일 | 2월 9일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [밤의 모독자](/ko/psychubes/blasphemer-of-night/), [오락 지상주의](/ko/psychubes/luxurious-leisure/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [진홍의 진실](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/bkornblume/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,326 | 255 | 100 | 115 | 140 |
| 0 | 30 | 2,013 | 387 | 152 | 175 | 140 |
| 1 | 40 | 3,374 | 649 | 254 | 292 | 158 |
| 2 | 50 | 5,031 | 968 | 379 | 436 | 176 |
| 3 | 60 | 5,919 | 1,139 | 445 | 512 | 194 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 소매 조심

**1단계**: 광역 공격, 적군 2명에게 135%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 30%의

추가 현실 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 200%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 45%의

추가 현실 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 335%의

현실 피해를 줌. 목표가 \[속성 감소\]

\[상태 이상\] \[제어\] 중인 경우, 75%의

추가 현실 피해를 줌.

### 입조심

**1단계**: 광역 약화, 모든 적군의 현실 방어

15% 감소, 받는 피해 15% 증가.

2턴간 지속.

**2단계**: 광역 약화, 모든 적군의 현실 방어

20% 감소, 받는 피해 20% 증가.

2턴간 지속.

**3단계**: 광역 약화, 모든 적군의 현실 방어

25% 감소, 받는 피해 25% 증가.

3턴간 지속.

## 최종 술식: 초대받지 않은 평론가

단일 공격, 550%의 현실 피해를 줌. 명중 시 대상에게 3턴간 \[봉인\] 상태 부여. 목표가 \[봉인\] 상태에 진입할 수 없는 경우, 목표의 열정 -2

## 계승

**통찰 1 · 역류**: 적군이 \[속성 감소\] \[상태 이상\] \[제어\] 중일 시 대상에게 주는 피해 20% 증가.

**통찰 2 · 역류Ⅱ**: 전투 진입 시 공격 5% 증가.

**통찰 3 · 역류Ⅲ**: \[속성 감소\] \[상태 이상\] \[제어\] 중인 적군이 공격 시 받는 피해 20% 감소.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 나무의 서 낱장 ×6, 덜덜 이빨 ×4, 정체불명의 뼈 ×3 |
| 2 | 50 | 톱니 동전 30,000, 나무의 서 두루마리 ×8, 고운 소금 ×4, 신성한 은괴 ×3 |
| 3 | 60 | 톱니 동전 120,000, 나무의 서 전권 ×12, 미치광이 헛소리 ×6, 선악과 ×2 |

## 형상

**형상 1**: **초대받지 않은 평론가** 주는 현실 피해가 625%까지 증가

**형상 2**: **소매 조심**주문 1/2/3단계 시 목표가 \[속성 감소\] \[상태 이상\] \[제어\] 중인 경우, 추가로 주는 현실 피해가 45/65/100%까지 증가.

**형상 3**: **초대받지 않은 평론가** 주는 현실 피해가 675%까지 증가

**형상 4**: **초대받지 않은 평론가** 주는 현실 피해가 750%까지 증가

**형상 5**: **초대받지 않은 평론가** 주는 현실 피해가 800%까지 증가

## 광상

**발상 1 · 레벨 1**: 턴 종료 시 자신이 해당 턴에 공격받지 않은 경우 열정 +1

**발상 1 · 레벨 2**: 턴 종료 시 해당 턴에 자신을 공격하지 않은 적군 유닛에게 \[쇠약\] 1스택 부여

**발상 1 · 레벨 3**: \[속성 감소\] \[상태 이상\] \[제어\] 상태의 적군에게 주는 피해 10% 추가 증가

**발상 1 · 레벨 4**: **초대받지 않은 평론가** 시전 시 자신의 방어 무시율 30% 증가. **초대받지 않은 평론가** 시전하기 전 목표 치명타 방어 20%감소, 2턴 지속

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **봉인**: 최종 술식 사용 불가.
- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Bkornblume | 柏林以东 | 柏林以東 | コーンブルメ | 콘블룸 |

## 세부 메커니즘

- 1.2 버전에서 입조심의 현실 방어 감소는 속성 감소에 속하며 상태 이상에는 속하지 않는다.[^1]

[^1]: [【重返未来1999】夜色陷阱？洁西卡0塑造全面评测丨共鸣 技能 组合搭配 培养建议 (Bilibili, 春风满马, 2023-08-17)](https://www.bilibili.com/video/BV19N411q7LB/)
