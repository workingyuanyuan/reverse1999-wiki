---
title: "갈기 모래"
description: "갈기 모래는 현실 피해를 주고 적 전체를 약화시키며 자신의 열정을 채우는 6성 야수 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "갈기 모래의 두 번째 발상은 중국 본토 서비스에만 출시되었다."
lastVerified: 2026-11-22
aliases:
  - "Shamane"
  - "鬃毛沙礫"
  - "鬃毛沙砾"
  - "シャーマィン"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Shamane.png"
    url: https://reverse1999.fandom.com/wiki/File:Shamane.png
  - title: "이미지 파일, 2023-11-18 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c9/Shamane.png/revision/latest?cb=20231118210145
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
  - title: "Reverse: 1999 Wiki (Fandom), Shamane, 판 85056"
    url: https://reverse1999.fandom.com/wiki/Shamane?oldid=85056
  - title: "【重返未来1999】兽系柏林？鬃毛沙砾0塑造全面评测丨新心相评测 技能解析 组合搭配 共鸣 (Bilibili, 春风满马, 2023-09-07)"
    url: https://www.bilibili.com/video/BV1Wh4y1P7vH/
---

![갈기 모래 전신 일러스트](/art/characters/shamane.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 6성 |
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 태그 | 공격, 술식, 보조 |
| 생일 | 3월 22일 |
| 공명 변조 | [Z자형 그룹](/ko/systems/resonance/): 이해, 정성, 연민, 편안과 태연, 순환 균형 |
| 게임 내 추천 의지 | [헤아릴 수 있는 마음](/ko/psychubes/the-carat-of-a-heart/), [멋진 신세계](/ko/psychubes/brave-new-world/), [또 다른 이야기](/ko/psychubes/another-story/) |
| 중국 본토 출시 | 2023-09-07 |
| 글로벌 출시 | 글로벌 클라이언트에 있음 |
| 의상 | [마나우스의 흔적](/ko/garments/store/) |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/shamane/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,626 | 249 | 117 | 113 | 191 |
| 0 | 30 | 2,468 | 378 | 178 | 172 | 191 |
| 1 | 40 | 4,137 | 633 | 297 | 288 | 216 |
| 2 | 50 | 6,169 | 944 | 443 | 430 | 241 |
| 3 | 60 | 7,258 | 1,110 | 520 | 505 | 266 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 견습 무용술

**1단계**: 단일 공격, 200%의 현실 피해를 줌.

**2단계**: 단일 공격, 250%의 현실 피해를 줌. 자신에게 \[자연의 비호\] 1스택 부여.

**3단계**: 단일 공격, 450%의 현실 피해를 줌. 자신에게 \[자연의 비호\] 1스택 부여.

### 영혼의 매개체

**1단계**: 광역 약화, 모든 적군의 받는 피해 10% 증가. 현실 방어, 정신 방어 15% 감소. 2턴간 지속.

**2단계**: 광역 약화, 모든 적군의 받는 피해 20% 증가. 현실 방어, 정신 방어 15% 감소. 2턴간 지속.

**3단계**: 광역 약화, 모든 적군의 받는 피해 30% 증가. 현실 방어, 정신 방어 15% 감소. 3턴간 지속.

## 최종 술식: 인류의 의지

광역 공격, 모든 적군에게 250%의 현실 피해를 줌. 주 목표에게 주는 치명타율 증가 효과가 20% 증가, 초과한 치명타율은 치명타 피해로 전환. 추가로 250%의 현실 피해를 줌.

## 계승

**통찰 1 · 고대의 지혜**: 공격 시 목표가 보유한 \[속성 감소\] 상태 1개당 주는 피해 8%(최대 24%) 증가. 전투 진입 시 \[자연의 비호\] 2스택 획득.

**통찰 2 · 고대의 지혜**: 전투 진입 시 주는 피해 8% 증가.

**통찰 3 · 고대의 지혜**: 2턴 시작 시마다 \[자연의 비호\] 1스택 획득.

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 18,000, 야수의 서 낱장 ×6, 부서진 뼛조각 ×6, 고운 소금 ×5 |
| 2 | 50 | 톱니 동전 40,000, 야수의 서 두루마리 ×10, 행운의 주문 ×6, 황금 펜듈럼 ×3 |
| 3 | 60 | 톱니 동전 200,000, 야수의 서 전권 ×16, 은빛 탄환 ×6, 미스틸테인 ×3 |

## 형상

**형상 1**: **고대의 지혜** 전투 진입 시 \[자연의 비호\] 3스택 추가 획득

**형상 2**: **인류의 의지** 주 목표에게 주는 치명타율 증가 효과 60%로 변경

**형상 3**: **견습 무용술** 주문 1/2/3단계 시 주는 현실 피해가 220/280/500%까지 증가

**형상 4**: **인류의 의지** 모든 적군에게 주는 현실 피해 300%까지 증가

**형상 5**: **인류의 의지** 주 목표에게 주는 치명타율 증가 효과 100%로 변경

## 광상

**발상 1 · 레벨 1**: 다른 아군이 최종 술식 시전 후 자신은 \[울렁임\] 2스택 획득

**발상 1 · 레벨 2**: 최종 술식 시전 후 최대한 \[울렁임\]을 전부 소모, 2스택을 소모할 때마다 랜덤 아군 1명 열정 +1

**발상 1 · 레벨 3**: \[울렁임\]을 소모해 아군의 1 열정 회복 시 해당 아군이 \[예의\] 5스택 획득

**발상 1 · 레벨 4**: 다른 아군이 최종 술식 시전 후 자신은 \[울렁임\] 1스택 획득. 최종 술식을 시전하기 전에는 자신이 \[울렁임\] 2스택 획득

## 상태

- **자연의 비호**: 최종 술식 사용 후 해당 상태 5스택 소모(부족한 경우 전부 소모), 같은 수량의 열정 회복.
- **울렁임**: 술식 위력 5% 증가, 최대 10스택 중첩(해제 불가)
- **예의**: 술식 위력 3% 증가(효과 중첩 가능, 최대 100스택 중첩, 해제 불가, 최종 술식 시전 후 소멸).

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Shamane | 鬃毛沙砾 | 鬃毛沙礫 | シャーマィン | 갈기 모래 |

## 세부 메커니즘

- 1.3 버전에서 영혼의 매개체 하나만으로 고대의 지혜가 세는 속성 감소 3종을 목표에게 걸 수 있다.[^1]
- 1.3 버전에서 [투스 페어리](/ko/arcanists/tooth-fairy/)의 유치 수집가가 거는 치명타 저항률 감소와 치명타 방어 감소는 고대의 지혜에서 속성 감소 2종으로 계산된다.[^1]
- 1.3 버전에서 [투스 페어리](/ko/arcanists/tooth-fairy/)의 유치 수집가나 의식 혼란으로 낮춘 목표의 치명타 저항률은 인류의 의지가 치명타 피해로 전환하는 초과 치명타율에 포함된다.[^1]

[^1]: [【重返未来1999】兽系柏林？鬃毛沙砾0塑造全面评测丨新心相评测 技能解析 组合搭配 共鸣 (Bilibili, 春风满马, 2023-09-07)](https://www.bilibili.com/video/BV1Wh4y1P7vH/)

## 판본 차이

- 갈기 모래의 발상 2는 중국 본토 서비스에만 출시되었다.
