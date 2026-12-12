---
title: "노라"
description: "노라는 현실 피해를 주고 팀이 잃은 예비 주문을 되살려 주는 4성 영혼 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "노라는 아군이 쓰지 않고 잃은 예비 주문만 저장한다. 저장한 카드는 3번째 턴 시작 때 저절로 돌아오거나, 최종 술식으로 곧바로 돌아온다."
lastVerified: 2026-11-22
aliases:
  - "NORA"
  - "諾拉"
  - "诺拉"
  - "ノラ"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:NORA.png"
    url: https://reverse1999.fandom.com/wiki/File:NORA.png
  - title: "이미지 파일, 2026-07-26 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/9/93/NORA.png/revision/latest?cb=20260726014247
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
  - title: "Reverse: 1999 Wiki (Fandom), NORA, 판 92540"
    url: https://reverse1999.fandom.com/wiki/NORA?oldid=92540
---

![노라 전신 일러스트](/art/characters/nora.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 4성 |
| 영감 | 영혼 |
| 피해 유형 | 현실 |
| 태그 | 보조, 공격, 덮어쓰기 |
| 생일 | 4월 22일 |
| 공명 변조 | [T자형 그룹](/ko/systems/resonance/): 이해, 정성, 광분, 격려, 제한 없는 상상 |
| 게임 내 추천 의지 | [균형 유지](/ko/psychubes/balance-please/) |
| 중국 본토 출시 | 2026-07-23 |
| 글로벌 출시 | 2026-07-23 |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/nora/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 242 | 105 | 105 | 276 |
| 0 | 30 | 1,816 | 368 | 159 | 159 | 276 |
| 1 | 40 | 3,045 | 616 | 266 | 266 | 312 |
| 2 | 50 | 4,540 | 919 | 397 | 397 | 348 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 채찍 기법

**1단계**: 단일 공격, 200%의 현실 피해를 줌.

**2단계**: 단일 공격, 300%의 현실 피해를 줌, 이번 공격의 방어 무시율 15% 증가

**3단계**: 단일 공격, 500%의 현실 피해를 줌, 이번 공격의 방어 무시율 30% 증가

### 채워지지 않는 위

**1단계**: 자신 강화, 자신에게 \[사전준비·노라Ⅰ\] 1스택 부여

**2단계**: 자신 강화, 자신에게 \[사전준비·노라Ⅱ\] 1스택 부여

**3단계**: 자신 강화, 자신에게 \[사전준비·노라Ⅲ\] 1스택 부여

## 최종 술식: 무엇보다 열성적인 사랑

광역 공격, 모든 적군에게 550%의 현실 피해를 줌. 공격 후 저장 중인 주문을 즉시 주문 구역으로 반환, 모든 아군이 \[분홍색 무장\]을 획득, 2턴간 지속

## 계승

**통찰 1 · 최고의 수리 스테이션**: 준비 효과로 인해 아군 캐릭터의 주문이 사라질 시, 노라가 해당 주문을 복제하여 저장하고 자신의 열정 +1, 매 턴 최대 2회 발동. 저장된 주문은 3턴 후 턴 시작 시 1단계 더 높은 \[보존\] 효과 덮어쓰기 후 주문 구역에 반환, 주문은 동시에 최대 4장까지 저장 가능.

**통찰 2 · 최고의 수리 스테이션Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 8,000, 나무의 서 낱장 ×2, 야수의 서 낱장 ×2, 은광석 ×4, 고운 소금 ×2 |
| 2 | 50 | 톱니 동전 25,000, 나무의 서 두루마리 ×4, 야수의 서 두루마리 ×4, 행운의 주문 ×5, 쌍두골 ×2 |

## 형상

**형상 1**: **채찍 기법** 주문 1/2/3단계 시 주는 현실 피해 240/360/600%까지 증가

**형상 2**: \[분홍색 무장\] 지속 턴 수가 3턴까지 증가

**형상 3**: **무엇보다 열성적인 사랑** 주는 현실 피해가 700%까지 증가

**형상 4**: **최고의 수리 스테이션**에 저장된 주문 최대치 6까지 증가

**형상 5**: \[분홍색 무장\] 1/2/3단계 주문 시전 시, 이번 공격 마법 위력 20%/30%/40%까지 증가, 주는 피해 20%/30%/40% 증가

## 상태

- **사전준비·노라Ⅰ**: 다음 턴 시작 시 1단계 예비 주문-채찍 기법 1장 생성(효과 중첩 가능)
- **사전준비·노라Ⅱ**: 다음 턴 시작 시 2단계 예비 주문-채찍 기법 1장 생성(효과 중첩 가능)
- **사전준비·노라Ⅲ**: 다음 턴 시작 시 3단계 예비 주문-채찍 기법 1장 생성(효과 중첩 가능)
- **분홍색 무장**: 1/2/3단계 주문 시전 시, 이번 공격 마법 위력 15%/20%/30%까지 증가, 주는 피해 15%/20%/30% 증가
- **보존**: 주문 표면 덮어쓰기, 아군 주문 획득 수량 최대치에 포함되지 않음(다른 주문 표면 덮어쓰기 효과와 중첩 불가)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| NORA | 诺拉 | 諾拉 | ノラ | 노라 |
