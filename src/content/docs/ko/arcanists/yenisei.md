---
title: "예니세이"
description: "예니세이는 정신 피해를 주고 팀을 치료하며 보호막과 면역을 주는 5성 천체 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "예니세이의 최종 술식이 주는 면역은 1턴만 지속되고, 보호막은 2턴 지속된다."
lastVerified: 2026-11-22
aliases:
  - "Yenisei"
  - "小葉尼塞"
  - "小叶尼塞"
  - "エニセイ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Yenisei.png"
    url: https://reverse1999.fandom.com/wiki/File:Yenisei.png
  - title: "이미지 파일, 2024-01-15 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/f4/Yenisei.png/revision/latest?cb=20240115155415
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
  - title: "Reverse: 1999 Wiki (Fandom), Yenisei, 판 85079"
    url: https://reverse1999.fandom.com/wiki/Yenisei?oldid=85079
---

![예니세이 전신 일러스트](/art/characters/yenisei.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 천체 |
| 피해 유형 | 정신 |
| 태그 | 치료, 면역 |
| 생일 | 3월 4일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2024-01-11 |
| 글로벌 출시 | 2024-05-30 |
| 의상 | [강가 산책](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/yenisei/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,575 | 207 | 120 | 120 | 275 |
| 0 | 30 | 2,390 | 314 | 182 | 182 | 275 |
| 1 | 40 | 4,008 | 526 | 304 | 304 | 311 |
| 2 | 50 | 5,976 | 784 | 454 | 454 | 347 |
| 3 | 60 | 7,031 | 922 | 534 | 534 | 383 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 착실한 자

**1단계**: 단일 공격, 200%의 정신 피해를 줌.

**2단계**: 단일 공격, 200%의 정신 피해를 줌. 명중 시 대상이 주는 피해 20% 감소, 2턴간 지속.

**3단계**: 단일 공격, 350%의 정신 피해를 줌. 명중 시 대상이 주는 피해 25% 감소, 2턴간 지속.

### 물의 언어

**1단계**: 단일 치료, 아군 단일 유닛이 사용자 최대 HP×15%의 HP 회복, 또한 \[견고\] 1스택 부여. 이후 아군 중 HP 비율이 가장 낮은 캐릭터가 사용자 최대 HP×10%의 HP 추가 회복.

**2단계**: 단일 치료, 아군 단일 유닛이 사용자 최대 HP×25%의 HP 회복, 또한 \[견고\] 1스택 부여. 이후 아군 중 HP 비율이 가장 낮은 캐릭터가 사용자 최대 HP×15%의 HP 추가 회복, 또한 \[견고\] 1스택 부여.

**3단계**: 단일 치료, 아군 단일 유닛이 사용자 최대 HP×40%의 HP 회복, 또한 \[견고\] 1스택 부여. 이후 아군 중 HP 비율이 가장 낮은 캐릭터가 사용자 최대 HP×25%의 HP 추가 회복, 또한 \[견고\] 1스택 부여.

## 최종 술식: 물길은 모든 것을 안다

광역 강화, 모든 아군이 사용자 최대 HP×25%의 \[보호막\] 획득, 2턴간 지속. 또한 1턴간 \[면역\] 상태 진입. 자신에게 \[흐름\] 2스택 추가 부여.

## 계승

**통찰 1 · 과도한 보호욕**: 2/3단계 디버프 유형 일반 주문 사용 시, \[흐름\] 1스택 소모, 자신의 열정 +1. 전투 진입 즉시 \[흐름\] 2스택 획득.

**통찰 2 · 과도한 보호욕Ⅱ**: 전투 진입 시 치료율 10% 증가.

**통찰 3 · 과도한 보호욕Ⅲ**: 치료 유형 일반 주문 사용 시, \[흐름\] 1스택 소모, 자신이 1턴간 \[주문 강화Ⅰ\] 상태 진입(자신이 \[주문 강화Ⅰ\] 상태가 아닐 경우에만 유효).

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 천체의 서 낱장 ×6, 부서진 뼛조각 ×4, 고운 소금 ×4 |
| 2 | 50 | 톱니 동전 30,000, 천체의 서 두루마리 ×8, 행운의 주문 ×5, 황금 펜듈럼 ×2 |
| 3 | 60 | 톱니 동전 120,000, 천체의 서 전권 ×12, 은빛 탄환 ×4, 미스틸테인 ×2 |

## 형상

**형상 1**: **착실한 자** 주문 1/2/3단계 시 주는 정신 피해가 220/230/400%까지 증가

**형상 2**: **과도한 보호욕** 전투 진입 시 \[흐름\] 1스택 추가 획득

**형상 3**: **물길은 모든 것을 안다** 모든 아군에게 주는 \[보호막\] 효과가 예니세이 최대 HP×30%까지 증가.

**형상 4**: **과도한 보호욕** 전투 진입 시 치료율 8% 추가 증가.

**형상 5**: **물길은 모든 것을 안다** 모든 아군에게 주는 \[보호막\] 효과가 예니세이 최대 HP×35%까지 증가.

## 상태

- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **보호막**: 지속시간 동안 피해 1회 방어.
- **면역**: \[속성 감소\] \[상태 이상\] \[제어\]의 영향을 받지 않음.
- **흐름**: 소모 후 열정 증가 또는 주문 강화 효과 획득(최대 3스택 중첩).
- **주문 강화Ⅰ**: 턴 시작 시 랜덤 1장의 주문 단계 +1
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Yenisei | 小叶尼塞 | 小葉尼塞 | エニセイ | 예니세이 |
