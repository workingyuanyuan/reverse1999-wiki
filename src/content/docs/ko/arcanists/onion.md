---
title: "어니언"
description: "어니언은 현실 피해를 주고 최종 술식 뒤 적의 공격을 끌어오는 3성 암석 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "그저 연출일 뿐은 현재 HP가 50% 미만인 대상에게만 추가 피해를 주며, 형상 4에서 이 기준이 60%로 오른다."
lastVerified: 2026-11-22
aliases:
  - "ONiON"
  - "洋蔥頭"
  - "洋葱头"
  - "オニオン"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:ONiON.png"
    url: https://reverse1999.fandom.com/wiki/File:ONiON.png
  - title: "이미지 파일, 2023-11-05 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/a/a7/ONiON.png/revision/latest?cb=20231105090019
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
  - title: "Reverse: 1999 Wiki (Fandom), ONiON, 판 88264"
    url: https://reverse1999.fandom.com/wiki/ONiON?oldid=88264
---

![어니언 전신 일러스트](/art/characters/onion.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 3성 |
| 영감 | 암석 |
| 피해 유형 | 현실 |
| 태그 | 공격 |
| 생일 | 2월 5일 |
| 공명 변조 | [십자형 그룹](/ko/systems/resonance/): 이해, 정성, 불시의 의아함, 희망, 순식간의 광증 |
| 게임 내 추천 의지 | [기나긴 속삭임](/ko/psychubes/long-night-talk/), [고통의 여정](/ko/psychubes/take-the-hard-journey/), [용감한 전진](/ko/psychubes/lets-set-sail/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [스포츠 속보](/ko/garments/events/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/onion/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,219 | 236 | 99 | 83 | 213 |
| 0 | 30 | 1,850 | 358 | 150 | 127 | 213 |
| 1 | 40 | 3,101 | 600 | 252 | 212 | 241 |
| 2 | 50 | 4,625 | 894 | 376 | 316 | 269 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 허상이 아닌 사실

**1단계**: 단일 공격, 180%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 40%의 추가 현실

피해를 줌.

**2단계**: 단일 공격, 270%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 60%의 추가 현실

피해를 줌.

**3단계**: 단일 공격, 450%의 현실 피해를 줌.

목표가 \[속성 감소\] \[상태 이상\]

\[제어\] 중인 경우, 100%의 추가 현실

피해를 줌.

### 그저 연출일 뿐

**1단계**: 단일 공격, 160%의 현실 피해를 줌.

목표의 HP가 50%보다 낮을 경우,

60%의 추가 현실 피해를 줌.

**2단계**: 단일 공격, 240%의 현실 피해를 줌.

목표의 HP가 50%보다 낮을 경우,

90%의 추가 현실 피해를 줌.

**3단계**: 단일 공격, 400%의 현실 피해를 줌.

목표의 HP가 50%보다 낮을 경우,

150%의 추가 현실 피해를 줌.

## 최종 술식: 자주 발생하는 괴현상

광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 모든 아군에게 \[견고\] 2스택 부여.

## 계승

**통찰 1 · 깨어난 자**: 최종 술식 사용 후 \[도발\] 상태 진입, 받는 피해 30% 감소, 1턴간 지속.

**통찰 2 · 깨어난 자Ⅱ**: 전투 진입 시 피해 회복 10% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 5,000, 암석의 서 낱장 ×2, 암염 ×2 |
| 2 | 50 | 톱니 동전 20,000, 암석의 서 두루마리 ×4, 정체불명의 뼈 ×2, 이빨 상자 ×2 |

## 형상

**형상 1**: **자주 발생하는 괴현상** 주는 현실 피해가 300%까지 증가

**형상 2**: **허상이 아닌 사실** 주문 1/2/3단계 시 목표가 \[속성 감소\] \[상태 이상\] \[제어\] 중인 경우, 추가 현실 피해가 65/95/160%까지 증가

**형상 3**: **자주 발생하는 괴현상** 주는 현실 피해가 350%까지 증가

**형상 4**: **그저 연출일 뿐** 추가 현실 피해를 주는 조건이 목표의 HP가 60%보다 낮을 경우로 변경

**형상 5**: **자주 발생하는 괴현상** 주는 현실 피해가 400%까지 증가

## 상태

- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **견고**: 공격받을 시 피해 감면 +25%(적용 후 1스택 감소)
- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| ONiON | 洋葱头 | 洋蔥頭 | オニオン | 어니언 |
