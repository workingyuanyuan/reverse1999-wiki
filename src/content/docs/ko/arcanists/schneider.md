---
title: "슈나이더"
description: "슈나이더는 메인 스토리에 나오는 5성 야수 영감 마도학자로 정신 피해를 주며, 플레이할 수 없다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "슈나이더의 스킬, 프로필, 음성은 두 클라이언트의 캐릭터 데이터에 있지만, 글로벌과 중국 본토 서비스 모두 그녀를 플레이 가능한 마도학자로 출시하지 않았다."
lastVerified: 2026-11-24
aliases:
  - "Schneider"
  - "斯奈德"
  - "シュナイダー"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Schneider.png"
    url: https://reverse1999.fandom.com/wiki/File:Schneider.png
  - title: "이미지 파일, 2023-10-25 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/ea/Schneider.png/revision/latest?cb=20231025021642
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
  - title: "Reverse: 1999 Wiki (Fandom), Schneider, 판 85053"
    url: https://reverse1999.fandom.com/wiki/Schneider?oldid=85053
  - title: "Reverse: 1999 Story Compendium, commit 32bb097: 5개 언어 읽기용 텍스트. 스토리 텍스트의 권리는 Bluepoch에 있다"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c/readable/story_reader_linked
---

![슈나이더 전신 일러스트](/art/characters/schneider.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 야수 |
| 피해 유형 | 정신 |
| 생일 | 10월 22일 |
| 중국 본토 출시 | 플레이 불가 |
| 글로벌 출시 | 플레이 불가 |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/schneider/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,257 | 241 | 103 | 103 | 356 |
| 0 | 30 | 1,908 | 367 | 157 | 157 | 356 |
| 1 | 40 | 3,199 | 614 | 262 | 262 | 403 |
| 2 | 50 | 4,770 | 916 | 391 | 391 | 450 |
| 3 | 60 | 5,611 | 1,077 | 459 | 459 | 497 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### 총을 쥔 사람

**1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 받는 피해 20% 증가, 1턴간 지속

**2단계**: 단일 공격, 230%의 정신 피해를 줌. 명중 시 대상이 받는 피해 25% 증가, 1턴간 지속.

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 명중 시 대상이 받는 피해 35% 증가, 1턴간 지속.

### 죄를 지은 사람

**1단계**: 단일 공격, 150%의 정신 피해를 줌. 명중 시 대상이 주는 피해 20% 감소, 1턴간 지속.

**2단계**: 단일 공격, 230%의 정신 피해를 줌. 명중 시 대상이 주는 피해 25% 감소, 1턴간 지속.

**3단계**: 단일 공격, 400%의 정신 피해를 줌. 명중 시 대상이 주는 피해 35% 감소, 1턴간 지속.

## 최종 술식: 단결된 검은 국가

광역 공격, 모든 적군에게 360%의

정신 피해를 줌. 자신의 열정 +1

## 계승

**통찰 1 · 생존이란 이름으로**: 최종 술식 시전 후 열정 +1

**통찰 2 · 생존이란 이름으로Ⅱ**: 전투 진입 시 흡혈률 10% 증가.

**통찰 3 · 생존이란 이름으로Ⅲ**: 다른 아군 퇴장 시 열정 +2

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 야수의 서 낱장 ×6, 은광석 ×5, 액체 전율 ×3 |
| 2 | 50 | 톱니 동전 30,000, 야수의 서 두루마리 ×8, 고운 소금 ×4, 쌍두골 ×3 |
| 3 | 60 | 톱니 동전 120,000, 야수의 서 전권 ×12, 은빛 탄환 ×5, 선악과 ×2 |

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Schneider | 斯奈德 | 斯奈德 | シュナイダー | 슈나이더 |

## 스토리 등장

슈나이더는 메인 스토리의 다음 스테이지에서 대사가 있다:

- [우리들의 시대에](/ko/story/in-our-time/): [1ST-09 시큐리티 카니발](/ko/story/in-our-time/1st-09/), [1ST-12 에피타이저](/ko/story/in-our-time/1st-12/), [1ST-13 피리 부는 사나이](/ko/story/in-our-time/1st-13/), [1ST-14 폭풍의 눈](/ko/story/in-our-time/1st-14/), [1ST-15 지하 비밀 통로](/ko/story/in-our-time/1st-15/), [1ST-16 천국의 사도](/ko/story/in-our-time/1st-16/)
- [밤은 부드러워라](/ko/story/tender-is-the-night/): [2ND-02 재건의 손](/ko/story/tender-is-the-night/2nd-02/), [2ND-03 초록 오렌지](/ko/story/tender-is-the-night/2nd-03/), [2ND-07 희소식](/ko/story/tender-is-the-night/2nd-07/), [2ND-08 대중 문학](/ko/story/tender-is-the-night/2nd-08/), [2ND-09 빛과 탄흔](/ko/story/tender-is-the-night/2nd-09/), [2ND-11 폴리포션](/ko/story/tender-is-the-night/2nd-11/), [2ND-14 반려견](/ko/story/tender-is-the-night/2nd-14/), [2ND-15 빈 옷장](/ko/story/tender-is-the-night/2nd-15/)
- [복낙원](/ko/story/paradise-regained/): [10TH-21 지나온 길의 순례](/ko/story/paradise-regained/10th-21/)

2장의 마지막 대사는 폭풍우가 오는 [2ND-15 빈 옷장](/ko/story/tender-is-the-night/2nd-15/)에서:

> **슈나이더:** **날 잊지 마**.
>
> **슈나이더:** 내 오른쪽 심장 소리를 기억해줘.
