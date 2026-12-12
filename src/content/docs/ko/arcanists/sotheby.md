---
title: "소더비"
description: "소더비는 현실 피해를 주고 적을 중독시키며 아군을 치료하는 6성 나무 마도학자이며, 광상이 있다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "소더비의 광상은 통찰 3 레벨 30에서야 열리며, 광상 1레벨은 통찰 3 계승을 더 오래 지속되는 유합으로 바꾼다."
lastVerified: 2026-11-22
aliases:
  - "Sotheby"
  - "蘇芙比"
  - "苏芙比"
  - "サザビー"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Sotheby.png"
    url: https://reverse1999.fandom.com/wiki/File:Sotheby.png
  - title: "이미지 파일, 2023-11-03 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/80/Sotheby.png/revision/latest?cb=20231103041312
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
  - title: "Reverse: 1999 Wiki (Fandom), Sotheby, 판 85059"
    url: https://reverse1999.fandom.com/wiki/Sotheby?oldid=85059
  - title: "【重返未来1999】短板明显！苏芙比简单评测丨组合搭配 技能解析 教你避免短板 (Bilibili, 春风满马, 2023-05-31)"
    url: https://www.bilibili.com/video/BV1to4y1K77P/
---

![소더비 전신 일러스트](/art/characters/sotheby.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 6성 |
| 영감 | 나무 |
| 피해 유형 | 현실 |
| 태그 | 치료, 중독 |
| 생일 | 4월 15일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [친절한 퇴마사](/ko/psychubes/your-friendly-exorcist/), [무색](/ko/psychubes/her-mournful-face/) |
| 중국 본토 출시 | 2023-05-31 |
| 글로벌 출시 | 2023-10-26 |
| 의상 | [딥 인 더 커튼](/ko/garments/store/), [붉은 실의 인연](/ko/garments/store/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/sotheby/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,656 | 246 | 116 | 116 | 204 |
| 0 | 30 | 2,513 | 374 | 176 | 176 | 204 |
| 1 | 40 | 4,213 | 626 | 294 | 294 | 231 |
| 2 | 50 | 6,282 | 933 | 438 | 438 | 258 |
| 3 | 60 | 7,390 | 1,097 | 515 | 515 | 285 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 용량 3배!

**1단계**: 광역 공격, 적군 2명에게 80%의 현실 피해를 줌. 명중 시 대상에게 2턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌.

**2단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 명중 시 대상에게 3턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌.

**3단계**: 광역 공격, 적군 2명에게 200%의 현실 피해를 줌. 명중 시 대상에게 5턴간 \[중독\] 상태 부여, 턴 종료 시마다 대상에게 사용자 공격×30%의 고정 피해를 줌.

### 농축된 정수!

**1단계**: 광역 치료, 모든 아군에게 2턴간

\[유합\] 상태 부여, 턴 시작 시마다

사용자 공격×50%의 HP 회복.

**2단계**: 광역 치료, 모든 아군에게 2턴간

\[유합\] 상태 부여, 턴 시작 시마다

사용자 공격×75%의 HP 회복.

**3단계**: 광역 치료, 모든 아군에게 2턴간

\[유합\] 상태 부여, 턴 시작 시마다

사용자 공격×125%의 HP 회복.

## 최종 술식: 모두 섞어버려!

광역 공격, 모든 적군에게 350%의

현실 피해를 줌. 즉시 모든 캐릭터의

\[중독\] \[유합\] 효과 결산.

## 계승

**통찰 1 · 천재 숙녀\~**: \[용량 3배!\]가 부여하는 \[중독\] 상태 1턴 연장.

**통찰 2 · 천재 숙녀\~Ⅱ**: 전투 진입 시 치료율 10% 증가.

**통찰 3 · 천재 숙녀\~Ⅲ**: \[농축된 정수!\]가 \[유합\] 상태 부여 전, 모든 아군이 현재 보유한 \[유합\] 상태 우선 결산.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 18,000, 나무의 서 낱장 ×6, 암염 ×6, 정체불명의 뼈 ×5 |
| 2 | 50 | 톱니 동전 40,000, 나무의 서 두루마리 ×10, 투박한 은괴 ×4, 스마트 버드 ×5 |
| 3 | 60 | 톱니 동전 200,000, 나무의 서 전권 ×16, 백금 점괘판 ×5, 미스틸테인 ×3 |

## 형상

**형상 1**: **모두 섞어버려!** 주는 현실 피해가 450%까지 증가

**형상 2**: **용량 3배!** 추가되는 \[중독\] 고정 피해가 사용자 공격×40%까지 증가

**형상 3**: **농축된 정수!** \[유합\] 회복량이 사용자 공격×60/90/150%까지 증가

**형상 4**: **모두 섞어버려!** 주는 현실 피해가 500%까지 증가

**형상 5**: **용량 3배!** 추가되는 \[중독\] 고정 피해가 사용자 공격×50%까지 증가

## 광상

**발상 1 · 레벨 1**: \[유합\] 효과 강화: 공격받은 후 자신의 현재 HP 비율이 40%보다 낮을 경우 즉시 1회 발동하고, 지속 시간 1턴 감소, 중첩 가능으로 변경

**천재 숙녀**\~통찰Ⅲ 조정: \[농축된 정수!\]가 부여하는 \[유합\] 상태 1턴 연장

**발상 1 · 레벨 2**: 전투 진입 시 소더비가 보유한 최대 HP 1000당 자신의 치료율 7% 증가

**발상 1 · 레벨 3**: 전투 진입 시, 소더비가 보유한 공격 100포인트마다 자신의 중독 피해 보너스 2% 증가

**발상 1 · 레벨 4**: 턴 시작 시 자신에게 \[양방향 약제\] 1스택 부여

## 상태

- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **유합**: 턴 시작 시 사용자 공격에 따라 HP 회복.
- **양방향 약제**: 공격 후 모든 스택 소모, 1스택을 소모할 때마다 목표에게 \[중독\] 1개 부여, 턴 종료 시 사용자 공격\*30%의 고정 피해를 받음, 2턴간 지속, 모든 아군에게 2턴간 \[유합\] 부여(중첩 가능, 최대 2스택 중첩)

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Sotheby | 苏芙比 | 蘇芙比 | サザビー | 소더비 |

## 세부 메커니즘

- 1.0 버전에서 [소더비](/ko/arcanists/sotheby/)의 중독이 주는 고정 피해는 그녀의 공격에 따라서만 늘어나며, 피해를 늘리는 효과는 전혀 받지 않는다. 아군이 주는 피해 증가 버프와 영감 상성이 유리할 때의 추가 피해도 마찬가지다.[^1]
- 1.0 버전에서 [소더비](/ko/arcanists/sotheby/)의 용량 3배!로 건 중독은 한 번마다 별개의 상태 이상으로 계산되며, 한 상태의 중첩으로 합쳐지지 않는다. 따라서 그녀의 중독을 두 번 받은 적은 상태 이상 2개를 지니게 되어 [밤의 모독자](/ko/psychubes/blasphemer-of-night/)의 상태 이상 2개 이상 조건을 충족한다.[^1]

[^1]: [【重返未来1999】短板明显！苏芙比简单评测丨组合搭配 技能解析 教你避免短板 (Bilibili, 春风满马, 2023-05-31)](https://www.bilibili.com/video/BV1to4y1K77P/)
