---
title: "테넌트"
description: "테넌트는 현실 피해를 주고 아군에게 보호막을 주며 적의 현실 방어를 낮추는 5성 야수 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "은하수 한 다발의 보호막은 1턴 동안만 유지되며, 받는 피해 -20% 효과도 보호막이 남아 있는 동안에만 적용된다."
lastVerified: 2026-11-22
aliases:
  - "Tennant"
  - "坦南特"
  - "テナント"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Tennant.png"
    url: https://reverse1999.fandom.com/wiki/File:Tennant.png
  - title: "이미지 파일, 2023-11-02 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b0/Tennant.png/revision/latest?cb=20231102054533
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
  - title: "Reverse: 1999 Wiki (Fandom), Tennant, 판 90926"
    url: https://reverse1999.fandom.com/wiki/Tennant?oldid=90926
---

![테넌트 전신 일러스트](/art/characters/tennant.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 태그 | 보호막, 보조, 탄환 |
| 생일 | 9월 8일 |
| 공명 변조 | [십자형 그룹](/ko/systems/resonance/): 이해, 정성, 불시의 의아함, 희망, 순식간의 광증 |
| 게임 내 추천 의지 | [균형 유지](/ko/psychubes/balance-please/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [델리의 산책길](/ko/garments/store/), [감정사의 전쟁](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/tennant/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,257 | 244 | 135 | 92 | 242 |
| 0 | 30 | 1,908 | 370 | 204 | 140 | 242 |
| 1 | 40 | 3,199 | 620 | 342 | 234 | 274 |
| 2 | 50 | 4,770 | 924 | 510 | 348 | 306 |
| 3 | 60 | 5,611 | 1,086 | 601 | 410 | 338 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 반짝이는 다이아

**1단계**: 단일 공격, 200%의 현실 피해를 줌.

**2단계**: 단일 공격, 300%의 현실 피해를 줌.

**3단계**: 단일 공격, 500%의 현실 피해를 줌.

### 은하수 한 다발

**1단계**: 광역 강화, 모든 아군이 사용자

공격×80%의 \[보호막\] 획득, 1턴간

지속. 보호막이 존재할 시 받는 피해

20% 감소.

**2단계**: 광역 강화, 모든 아군이 사용자

공격×120%의 \[보호막\] 획득, 1턴간

지속. 보호막이 존재할 시 받는 피해

20% 감소.

**3단계**: 광역 강화, 모든 아군이 사용자

공격×200%의 \[보호막\] 획득, 1턴간

지속. 보호막이 존재할 시 받는 피해

20% 감소.

## 최종 술식: 진정한 마음 하나

단일 공격, 550%의 현실 피해를 줌.

이후 \[다이아 탄환\] 2개 획득.

## 계승

**통찰 1 · 아름다운 속임수**: 전투 진입 후 즉시 \[은하수 한 다발\] 1단계 시전, \[다이아 탄환\] 1개 획득(최대 1회 발동)

**통찰 2 · 아름다운 속임수Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

**통찰 3 · 아름다운 속임수Ⅲ**: 턴 시작 시 자신의 HP가 50%보다 낮을 경우, 즉시 \[은하수 한 다발\] 1단계 시전(최대 1회 발동)

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 야수의 서 낱장 ×6, 덜덜 이빨 ×4, 고운 소금 ×3 |
| 2 | 50 | 톱니 동전 30,000, 야수의 서 두루마리 ×8, 정체불명의 뼈 ×5, 신성한 은괴 ×4 |
| 3 | 60 | 톱니 동전 120,000, 야수의 서 전권 ×12, 미치광이 헛소리 ×5, 선악과 ×2 |

## 형상

**형상 1**: **진정한 마음 하나** 주는 현실 피해가 600%까지 증가

**형상 2**: **반짝이는 다이아** 주문 1/2/3단계 시 주는 현실 피해가 220/330/550%까지 증가

**형상 3**: **진정한 마음 하나** 주는 현실 피해가 650%까지 증가

**형상 4**: **은하수 한 다발** 주문 1/2/3단계 시 아군에 주는 \[보호막\] 효과가 사용자 공격×90/135/225%까지 증가

**형상 5**: **진정한 마음 하나** 주는 현실 피해가 700%까지 증가

## 광상

**발상 1 · 레벨 1**: **아름다운 속임수** 통찰I 효과가 전투 진입 후 **은하수 한 다발** 1단계 즉시 시전(최대 1회 적용)으로 변경. 홀수 턴 시작 시 자신이 \[다이아 탄환\] 1개 장착

**발상 1 · 레벨 2**: **진정한 마음 하나** 시전 시 아군이 보유한 탄알 1종마다 추가로 40%의 현실 피해를 줌, 해당 효과로 최대 200%의 현실 피해를 추가로 줌

**발상 1 · 레벨 3**: 아군이 임의의 행동 후, 자신의 \[다이아 탄환\]이 2개 이상일 경우 **반짝이는 다이아** 1단계 시전(턴마다 최대 1회 적용)

**발상 1 · 레벨 4**: 자신이 \[다이아 탄환\]을 2회 발동할 때마다 **은하수 한 다발** 1단계 즉시 시전(턴마다 최대 1회 적용)

## 상태

- **보호막**: 지속시간 동안 피해 1회 방어.
- **다이아 탄환**: 공격 후 2턴간 목표의 현실 방어 -30%(적용 후 1스택 감소)
- **은하수 한 다발**: 모든 아군이 보호막 획득.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Tennant | 坦南特 | 坦南特 | テナント | 테넌트 |
