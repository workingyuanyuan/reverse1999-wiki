---
title: "찰리"
description: "찰리는 단일 정신 피해를 주고 모든 적의 버프를 해제하는 5성 천체 영감 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "두 공격 주문의 추가 피해 조건이 다르다. 전기를 내리노라!는 속성 증가나 버프 상태 효과가 있을 때, 바람을 하사하노라!는 HP가 50% 미만일 때(형상 3부터는 80%) 발동한다."
lastVerified: 2026-11-22
aliases:
  - "Charlie"
  - "夏利"
  - "チャーリー"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Charlie.png"
    url: https://reverse1999.fandom.com/wiki/File:Charlie.png
  - title: "이미지 파일, 2023-10-21 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c9/Charlie.png/revision/latest?cb=20231021215215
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
  - title: "Reverse: 1999 Wiki (Fandom), Charlie, 판 84966"
    url: https://reverse1999.fandom.com/wiki/Charlie?oldid=84966
---

![찰리 전신 일러스트](/art/characters/charlie.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 천체 |
| 피해 유형 | 정신 |
| 태그 | 공격, 해제 |
| 생일 | 4월 23일 |
| 공명 변조 | [T자형 그룹](/ko/systems/resonance/): 이해, 정성, 광분, 격려, 제한 없는 상상 |
| 게임 내 추천 의지 | [풍족한 식탁](/ko/psychubes/a-satisfied-eater/), [우레와 같은 박수](/ko/psychubes/thunderous-applause/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [거울 속 인터루드](/ko/garments/pass/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/charlie/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 264 | 109 | 92 | 129 |
| 0 | 30 | 1,992 | 401 | 166 | 140 | 129 |
| 1 | 40 | 3,339 | 673 | 277 | 234 | 146 |
| 2 | 50 | 4,979 | 1,003 | 413 | 348 | 163 |
| 3 | 60 | 5,857 | 1,179 | 486 | 410 | 180 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 전기를 내리노라!

**1단계**: 단일 공격, 180%의 정신 피해를 줌.

자신이 \[속성 증가\] \[버프 상태\] 중인

경우, 40%의 추가 정신 피해를 줌.

**2단계**: 단일 공격, 270%의 정신 피해를 줌.

자신이 \[속성 증가\] \[버프 상태\] 중인

경우, 60%의 추가 정신 피해를 줌.

**3단계**: 단일 공격, 450%의 정신 피해를 줌.

자신이 \[속성 증가\] \[버프 상태\] 중인

경우, 100%의 추가 정신 피해를 줌.

### 바람을 하사하노라!

**1단계**: 단일 공격, 180%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 60%의 추가 정신 피해를 줌.

**2단계**: 단일 공격, 270%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 90%의 추가 정신 피해를 줌.

**3단계**: 단일 공격, 450%의 정신 피해를 줌.

자신의 현재 HP가 50%보다 낮을

경우, 150%의 추가 정신 피해를 줌.

## 최종 술식: 나 홀로 극장 위에

광역 공격, 모든 적군의 \[속성 증가\]

\[버프 상태\] \[카운터\] 해제 후

300%의 정신 피해를 줌.

## 계승

**통찰 1 · 극단장**: 턴 시작 시 자신의 HP가 50%보다 낮을 경우, 받는 피해 20% 감소, 치명타 방어 20% 증가, 1턴간 지속.

**통찰 2 · 극단장Ⅱ**: 전투 진입 시 공격 5% 증가.

**통찰 3 · 극단장Ⅲ**: 턴 시작 시 자신의 HP가 50%보다 높을 경우, 주는 피해 20% 증가. 1턴간 지속.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 천체의 서 낱장 ×6, 청소 주문 ×5, 로마 금화 ×3 |
| 2 | 50 | 톱니 동전 30,000, 천체의 서 두루마리 ×8, 액체 전율 ×5, 맨드레이크 절임 ×2 |
| 3 | 60 | 톱니 동전 120,000, 천체의 서 전권 ×12, 유룡의 뼈 표본 ×5, 황금 양털 ×2 |

## 형상

**형상 1**: **나 홀로 극장 위에** 주는 정신 피해가 350%까지 증가

**형상 2**: **전기를 내리노라!** 주문 1/2/3단계 시 추가 정신 피해가 60/90/150%까지 증가

**형상 3**: **바람을 하사하노라!** 추가 정신 피해를 주는 조건이 현재 자신의 HP가 80%보다 낮을 경우로 변경

**형상 4**: **나 홀로 극장 위에** 주는 정신 피해가 425%까지 증가

**형상 5**: **나 홀로 극장 위에** 주는 정신 피해가 500%까지 증가

## 상태

- **카운터**: 지속적인 카운터 상태 부여, 공격받을 시 효과 발동.

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Charlie | 夏利 | 夏利 | チャーリー | 찰리 |
