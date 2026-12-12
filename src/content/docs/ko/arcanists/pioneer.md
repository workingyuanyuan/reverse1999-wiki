---
title: "파이오니어"
description: "파이오니어는 정신 피해를 주고 아군에게 보호막을 씌우며 위치별 버프를 얻는 3성 영혼 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "떠돌이 판매원 버프는 파이오니어가 선 위치(1~4번)에 따라 달라지며, 매 턴 시작 시와 위치 이동 후에 다시 적용된다."
lastVerified: 2026-11-22
aliases:
  - "Pioneer"
  - "先驅者"
  - "先驱者"
  - "パイオニア"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Pioneer.png"
    url: https://reverse1999.fandom.com/wiki/File:Pioneer.png
  - title: "이미지 파일, 2024-07-01 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/2/2b/Pioneer.png/revision/latest?cb=20240701152347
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
  - title: "Reverse: 1999 Wiki (Fandom), Pioneer, 판 102344"
    url: https://reverse1999.fandom.com/wiki/Pioneer?oldid=102344
---

![파이오니어 전신 일러스트](/art/characters/pioneer.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 3성 |
| 영감 | 영혼 |
| 피해 유형 | 정신 |
| 태그 | 보호막, 변위, 보조 |
| 생일 | 7월 9일 |
| 공명 변조 | [U자형 그룹](/ko/systems/resonance/): 광분, 포식, 고요, 절제, 편안과 태연 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2024-06-27 |
| 글로벌 출시 | 2024-10-31 |
| 의상 | [피부 장식물](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/pioneer/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,596 | 209 | 116 | 116 | 200 |
| 0 | 30 | 2,422 | 318 | 176 | 176 | 200 |
| 1 | 40 | 4,059 | 533 | 294 | 294 | 226 |
| 2 | 50 | 6,053 | 794 | 438 | 438 | 252 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 차별화 경쟁

**1단계**: 단일 공격, 목표에게 200%의 정신 피해를 줌, 이후 자신은 앞으로 1칸 이동

**2단계**: 단일 공격, 목표에게 300%의 정신 피해를 줌, 이후 자신은 앞으로 2칸 이동

**3단계**: 단일 공격, 목표에게 500%의 정신 피해를 줌, 이후 자신은 앞으로 3칸 이동

### 거래 성사 답례

**1단계**: 자신 카운터, 자신은 \[도발\] 획득, 현실 방어와 정신 방어 25% 증가, 2턴간 지속, 이후 자신은 뒤로 1칸 이동

**2단계**: 자신 카운터, 자신은 \[도발\] 획득, 현실 방어와 정신 방어 30% 증가, 2턴간 지속, 이후 자신은 뒤로 2칸 이동

**3단계**: 자신 카운터, 자신은 \[도발\] 획득, 현실 방어와 정신 방어 35% 증가, 3턴간 지속, 이후 자신은 뒤로 3칸 이동

## 최종 술식: 창문짝 또는 다리

단일 강화, 목표가 2턴간 파이오니어 최대 HP×50%의 보호막 획득, 목표와 파이오니어의 위치 교체, 목표는 위치를 변경한 후 해당 위치의 \[떠돌이 판매원\] 버프 획득, 또한 해당 버프의 지속 턴 +1

## 계승

**통찰 1 · 떠돌이 판매원**: 턴 시작 시와 위치 변경 후 자신의 위치에 따라 다른 버프 획득

1번 위치: \[열정의 선택\], 2번 위치: \[판매 방안\], 3번 위치: \[위험 관리\], 4번 위치 \[판매 후 서비스\]

**통찰 2 · 떠돌이 판매원Ⅱ**: 전투 진입 시 받는 피해 8% 감소.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 나무의 서 낱장 ×1, 야수의 서 낱장 ×1, 암염 ×2 |
| 2 | 50 | 톱니 동전 20,000, 나무의 서 두루마리 ×2, 야수의 서 두루마리 ×2, 정체불명의 뼈 ×2, 스마트 버드 ×2 |

## 형상

**형상 1**: **차별화 경쟁** 주는 정신 피해가 230/350/570%까지 증가

**형상 2**: **거래 성사 답례** 증가하는 현실 방어, 정신 방어가 30/35/40%까지 증가

**형상 3**: **창문짝 또는 다리** 획득하는 보호막이 최대 HP×70%까지 증가

**형상 4**: **떠돌이 판매원** \[판매 방안\]의 피해 보너스와 피해 감면 증가 효과가 25%로 증가

**형상 5**: **떠돌이 판매원** \[열정의 선택\]의 치명타율과 치명타 피해 증가효과가 30%로 증가

## 상태

- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨
- **열정의 선택**: 치명타율 +20%, 치명타 피해 +20%
- **판매 방안**: 피해 보너스 +20%, 피해 감면 +20%
- **위험 관리**: 피해 감면 +20%, 피해 회복 +20%
- **판매 후 서비스**: 공격을 받은 후 이번 피해의 30% 반사, 자신 최대 HP의 200%를 초과하지 않음

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Pioneer | 先驱者 | 先驅者 | パイオニア | 파이오니어 |
