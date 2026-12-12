---
title: "빨간 망토"
description: "빨간 망토는 적 2명에게 현실 피해를 주고 은 탄환을 장전하는 4성 암석 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "은 탄환 발사는 HP 50% 초과 대상에게만, 크게 휘두르기는 HP 50% 미만 대상에게만 추가 피해를 준다. 형상을 올리면 이 기준이 40%와 60%로 바뀐다."
lastVerified: 2026-11-22
aliases:
  - "Mondlicht"
  - "紅斗篷"
  - "红斗篷"
  - "モントリヒト"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Mondlicht.png"
    url: https://reverse1999.fandom.com/wiki/File:Mondlicht.png
  - title: "이미지 파일, 2023-11-04 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/3b/Mondlicht.png/revision/latest?cb=20231104185712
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
  - title: "Reverse: 1999 Wiki (Fandom), Mondlicht, 판 88285"
    url: https://reverse1999.fandom.com/wiki/Mondlicht?oldid=88285
---

![빨간 망토 전신 일러스트](/art/characters/mondlicht.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 태그 | 공격, 탄환 |
| 생일 | 1월 1일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [오락 지상주의](/ko/psychubes/luxurious-leisure/), [필요한 기록](/ko/psychubes/his-bounden-duty/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [은빛 총신](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/mondlicht/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,237 | 242 | 99 | 121 | 150 |
| 0 | 30 | 1,877 | 368 | 150 | 184 | 150 |
| 1 | 40 | 3,146 | 616 | 252 | 308 | 170 |
| 2 | 50 | 4,691 | 919 | 376 | 459 | 190 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 은 탄환 발사

**1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표의 HP가

50%보다 높을 경우, 50%의

추가 현실 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표의 HP가

50%보다 높을 경우, 75%의

추가 현실 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 300%의

현실 피해를 줌. 목표의 HP가

50%보다 높을 경우, 125%의

추가 현실 피해를 줌.

### 크게 휘두르기

**1단계**: 광역 공격, 적군 2명에게 120%의

현실 피해를 줌. 목표의 HP가

50%보다 낮을 경우, 50%의

추가 현실 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 180%의

현실 피해를 줌. 목표의 HP가

50%보다 낮을 경우, 75%의

추가 현실 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 300%의

현실 피해를 줌. 목표의 HP가

50%보다 낮을 경우, 125%의

추가 현실 피해를 줌.

## 최종 술식: 늑대보다 무서운

단일 공격, 450%의 현실 피해를 줌.

이번에 주는 피해×50%의 HP 회복.

## 계승

**통찰 1 · 사냥 본능**: 전투 진입 및 3턴마다 \[은 탄환\] 1개 획득.

**통찰 2 · 사냥 본능Ⅱ**: 전투 진입 시 공격 5% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 암석의 서 낱장 ×4, 암염 ×3, 행운의 주문 ×2 |
| 2 | 50 | 톱니 동전 25,000, 암석의 서 두루마리 ×8, 정체불명의 뼈 ×2, 이빨 상자 ×2 |

## 형상

**형상 1**: **늑대보다 무서운** 주는 현실 피해가 500%까지 증가

**형상 2**: **은 탄환 발사** 추가 현실 피해를 주는 조건이 목표의 HP가 40%보다 높을 경우로 변경

**형상 3**: **크게 휘두르기** 추가 현실 피해를 주는 조건이 목표의 HP가 60%보다 낮을 경우로 변경

**형상 4**: **늑대보다 무서운** 주는 현실 피해가 550%까지 증가

**형상 5**: **늑대보다 무서운** 주는 현실 피해가 600%까지 증가

## 상태

- **은 탄환**: 공격 후 3턴간 주 목표의 현실 방어 -20%(적용 후 1스택 감소)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Mondlicht | 红斗篷 | 紅斗篷 | モントリヒト | 빨간 망토 |
