---
title: "로렐라이"
description: "로렐라이는 정신 피해를 주고 팀의 치명타 피해를 올리는 5성 천체 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "로렐라이의 최종 술식과 통찰 1은 그 순간 팀의 주문 구역에 있는 주문 종류, 즉 공격, 버프, 디버프 카드에 따라 달라진다."
lastVerified: 2026-11-22
aliases:
  - "Lorelei"
  - "羅蕾萊"
  - "罗蕾莱"
  - "ローレライ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Lorelei.png"
    url: https://reverse1999.fandom.com/wiki/File:Lorelei.png
  - title: "이미지 파일, 2024-06-03 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/d/d0/Lorelei.png/revision/latest?cb=20240603153851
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
  - title: "Reverse: 1999 Wiki (Fandom), Lorelei, 판 85015"
    url: https://reverse1999.fandom.com/wiki/Lorelei?oldid=85015
  - title: "【重返未来1999】手牌检索？挂机辅助！——罗蕾莱0塑造全面评测丨强度简评 技能解析 出牌思路 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-06-01)"
    url: https://www.bilibili.com/video/BV1Uw4m1i7Pf/
---

![로렐라이 전신 일러스트](/art/characters/lorelei.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 천체 |
| 피해 유형 | 정신 |
| 태그 | 보조, 공격 |
| 생일 | 4월 16일 |
| 공명 변조 | [십자형 그룹](/ko/systems/resonance/): 이해, 정성, 불시의 의아함, 희망, 순식간의 광증 |
| 게임 내 추천 의지 | [미미한 청사진](/ko/psychubes/tiny-wish/) |
| 중국 본토 출시 | 2024-05-30 |
| 글로벌 출시 | 2024-09-19 |
| 의상 | [礁骨回响](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/lorelei/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 230 | 108 | 108 | 425 |
| 0 | 30 | 1,992 | 349 | 164 | 164 | 425 |
| 1 | 40 | 3,339 | 584 | 275 | 275 | 481 |
| 2 | 50 | 4,979 | 871 | 409 | 409 | 537 |
| 3 | 60 | 5,857 | 1,024 | 481 | 481 | 593 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 해안에서

**1단계**: 광역 공격, 적군 2명에게 120%의 정신 피해를 줌, 명중 후 목표에게 \[쇠약\] 1스택 부여

**2단계**: 광역 공격, 적군 2명에게 200%의 정신 피해를 줌, 명중 후 목표에게 \[쇠약\] 1스택 부여

**3단계**: 광역 공격, 적군 2명에게 300%의 정신 피해를 줌, 명중 후 목표에게 \[쇠약\] 1스택 부여

### 바다 너머의 통화

**1단계**: 광역 강화, 모든 아군의 치명타 피해 25% 증가, 피해 감면 15% 증가, 2턴간 지속.

**2단계**: 광역 강화, 모든 아군의 치명타 피해 35% 증가, 피해 감면 20% 증가, 2턴간 지속.

**3단계**: 광역 강화, 모든 아군의 치명타 피해 45% 증가, 피해 감면 25% 증가, 2턴간 지속.

## 최종 술식: 흘러가는 노래

광역 공격, 모든 적군에게 300%의 정신 피해를 줌. 시전 시 아군 주문 구역에 있는 지정 유형의 주문 1장마다 이번 공격이 보너스 획득

공격 유형 주문: 20%의 추가 정신 피해를 줌

버프 유형 주문: 치명타율 10% 증가

디버프 유형 주문: 방어 무시율 20% 증가

## 계승

**통찰 1 · 마음의 찬가**: 턴 시작 시 아군 주문 구역의 가장 많은 주문 유형에 따라 1턴간 아래 효과 발동

공격 유형 주문: 모든 아군이 주는 피해 15% 증가

버프 유형 주문: 모든 아군의 치명타율 15% 증가

디버프 유형 주문: 모든 적군이 주는 피해 15% 감소

**통찰 2 · 마음의 찬가Ⅱ**: 전투 진입 시 치명타율 10% 증가.

**통찰 3 · 마음의 찬가Ⅲ**: 최종 술식 사용 후 이번 공격이 치명타일 경우 자신의 열정 +1

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 천체의 서 낱장 ×6, 부서진 뼛조각 ×4, 멈추지 않는 바퀴 ×4 |
| 2 | 50 | 톱니 동전 30,000, 천체의 서 두루마리 ×8, 고운 소금 ×4, 이빨 상자 ×3 |
| 3 | 60 | 톱니 동전 120,000, 천체의 서 전권 ×12, 바퀴와 축의 심 ×4, 황금 양털 ×2 |

## 형상

**형상 1**: **흘러가는 노래** 공격 유형 주문이 추가로 주는 정신 피해가 40%까지 증가

**형상 2**: **흘러가는 노래** 버프 유형 주문으로 증가하는 치명타율이 20%까지 증가

**형상 3**: **마음의 찬가** 제공하는 피해 증가 효과가 20%까지 증가

**형상 4**: **흘러가는 노래** 디버프 유형 주문으로 증가하는 방어 무시율이 30%까지 증가

**형상 5**: **마음의 찬가** 제공하는 치명타율 증가 효과가 20%까지 증가

## 상태

- **쇠약**: 공격 시 피해 보너스 -25%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Lorelei | 罗蕾莱 | 羅蕾萊 | ローレライ | 로렐라이 |

## 세부 메커니즘

- 1.9 버전에서 각 캐릭터의 최종 술식 카드도 주문에 해당하며, 통찰 1 · 마음의 찬가는 주문 구역의 다른 주문과 함께 이를 센다.[^1]
- 1.9 버전에서 바다 너머의 통화의 치명타 피해 증가는 아군에게 걸리므로 [투스 페어리](/ko/arcanists/tooth-fairy/)와 [이졸데](/ko/arcanists/isolde/)가 적의 치명타 방어를 낮추는 디버프를 덮어쓰지 않고 그와 중첩된다.[^1]
- 1.9 버전에서 흘러가는 노래의 보너스는 캐릭터 본래의 주문과 최종 술식뿐 아니라 유명인 카드나 피조물로 얻은 지정 유형의 주문도 센다.[^1]

[^1]: [【重返未来1999】手牌检索？挂机辅助！——罗蕾莱0塑造全面评测丨强度简评 技能解析 出牌思路 配队＆心相＆共鸣 (Bilibili, 春风满马, 2024-06-01)](https://www.bilibili.com/video/BV1Uw4m1i7Pf/)
