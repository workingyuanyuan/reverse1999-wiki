---
title: "통찰과 레벨"
description: "리버스: 1999 통찰: 5·6성은 통찰 3에서 레벨 60, 2~4성은 레벨 50까지다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "통찰하면 마도학자는 레벨 1로 돌아가고 상한이 오른다. 2, 3, 4성 마도학자는 통찰 2 레벨 50이 최대다."
lastVerified: 2026-11-23
aliases:
  - "Insight and levels"
  - "洞悉與等級"
  - "洞悉与等级"
  - "洞察とレベル"
  - "Insight materials"
  - "Level cap"
  - "Sharpodonty"
  - "利齒子兒"
  - "利齿子儿"
  - "咬噛銭貨"
  - "톱니 동전"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: character_cosume.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_cosume.json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: HeroConfig.lua(레벨업 소모 계산)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/HeroConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: SkillConfig.lua(통찰로 오르는 능력치)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: character_rank.json과 재료 이름"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/json/character_rank.json
  - title: "Reverse: 1999 Wiki (Fandom), Insight, 판 20796"
    url: https://reverse1999.fandom.com/wiki/Insight?oldid=20796
---
## 통찰의 작동 방식

마도학자가 레벨 상한에 이르면 통찰로 상한을 올릴 수 있다. 통찰할 때마다 톱니 동전과 마도학자마다 다른 재료가 들고, 새 상한의 레벨 1로 돌아간다.

## 레벨 상한

| 희귀도 | 통찰 0 | 통찰 1 | 통찰 2 | 통찰 3 |
| --- | --- | --- | --- | --- |
| 6성 | 레벨 30 | 레벨 40 | 레벨 50 | 레벨 60 |
| 5성 | 레벨 30 | 레벨 40 | 레벨 50 | 레벨 60 |
| 4성 | 레벨 30 | 레벨 40 | 레벨 50 | — |
| 2성과 3성 | 레벨 30 | 레벨 40 | 레벨 50 | — |

## 통찰별 소모

| 희귀도 | 통찰 1 | 통찰 2 | 통찰 3 |
| --- | --- | --- | --- |
| 6성 | 18,000 톱니 동전 | 40,000 톱니 동전 | 200,000 톱니 동전 |
| 5성 | 12,000 톱니 동전 | 30,000 톱니 동전 | 120,000 톱니 동전 |
| 4성 | 8,000 톱니 동전 | 25,000 톱니 동전 | — |
| 2성과 3성 | 5,000 톱니 동전 | 20,000 톱니 동전 | — |

통찰 3에는 그 마도학자 영감의 서적과 더 높은 희귀도의 재료도 든다.

## 레벨업 소모

통찰 단계마다 레벨 1에서 상한까지 올리는 소모(미세입자 / 톱니 동전):

| 희귀도 | 통찰 0 | 통찰 1 | 통찰 2 | 통찰 3 | 모든 단계 |
| --- | --- | --- | --- | --- | --- |
| 6성 | 27,700 / 15,080 | 100,200 / 53,100 | 406,700 / 137,200 | 810,880 / 400,600 | 1,345,480 / 605,980 |
| 5성 | 27,700 / 15,080 | 100,200 / 53,100 | 406,700 / 137,200 | 810,880 / 400,600 | 1,345,480 / 605,980 |
| 4성 | 20,680 / 11,200 | 75,040 / 39,720 | 305,020 / 102,780 | — | 400,740 / 153,700 |
| 2성과 3성 | 16,620 / 8,930 | 60,120 / 31,860 | 244,020 / 82,320 | — | 320,760 / 123,110 |

각 단계의 레벨 1은 통찰로 얻으며 미세입자와 톱니 동전이 들지 않는다.

## 통찰마다 해금되는 것

| 통찰 | 해금 |
| --- | --- |
| 통찰 1 | 레벨 상한 40, 기본 능력치가 레벨 1 수치의 13.4%만큼 증가, 첫 번째 계승 패시브 |
| 통찰 2 | 레벨 상한 50, 기본 능력치가 레벨 1 수치의 13.4%만큼 증가, 두 번째 계승 패시브, 4성 이상 마도학자는 의상(소네트 제외) |
| 통찰 3 | 레벨 상한 60, 기본 능력치가 레벨 1 수치의 13.4%만큼 증가, 세 번째 계승 패시브(5성과 6성만), 광상이 있는 마도학자는 광상 개방 |

광상은 6성 마도학자는 통찰 3 레벨 30, 5성은 통찰 3 레벨 1에 열린다.

## 형상

같은 마도학자를 중복으로 얻으면 형상이 한 단계 오르고 형상 5가 최대다. 단계마다 스킬 하나가 바뀐다.
