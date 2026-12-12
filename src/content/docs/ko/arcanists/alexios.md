---
title: "알렉시오스"
description: "알렉시오스는 현실 피해를 주며 열정 대신 아드레날린을 쌓는 5성 야수 영감 암살 마도학자다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "알렉시오스에게는 열정이 없다. 턴 시작 시 아드레날린이 8에 도달하면 최종 술식을 자동으로 시전하고 아드레날린이 0으로 초기화된다."
lastVerified: 2026-11-22
aliases:
  - "Alexios"
  - "亞歷克西歐斯"
  - "阿利克西欧斯"
  - "アレクシオス"
art:
  - title: "Reverse: 1999 Wiki (Fandom), File:Alexios.png"
    url: https://reverse1999.fandom.com/wiki/File:Alexios.png
  - title: "이미지 파일, 2025-08-08 업로드"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/bd/Alexios.png/revision/latest?cb=20250808061052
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
  - title: "Reverse: 1999 Wiki (Fandom), Alexios, 판 84947"
    url: https://reverse1999.fandom.com/wiki/Alexios?oldid=84947
---

![알렉시오스 전신 일러스트](/art/characters/alexios.webp)

| 항목 | 내용 |
| --- | --- |
| 희귀도 | 5성 |
| 영감 | 야수 |
| 피해 유형 | 현실 |
| 태그 | 공격, 술식, 암살 |
| 생일 | 8월 7일 |
| 공명 변조 | [십자형 그룹](/ko/systems/resonance/): 이해, 정성, 불시의 의아함, 희망, 순식간의 광증 |
| 게임 내 추천 의지 | [밤의 모독자](/ko/psychubes/blasphemer-of-night/) |
| 중국 본토 출시 | 2025-08-28 |
| 글로벌 출시 | 2025-08-28 |
| 프로필 | [표지, 물품, 문화, 의상, 음성](/ko/arcanists/alexios/profile/) |

## 능력치

| 통찰 | 레벨 | HP | 공격 | 현실 방어 | 정신 방어 | 치명타 기술 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 241 | 92 | 92 | 637 |
| 0 | 30 | 2,097 | 367 | 140 | 140 | 637 |
| 1 | 40 | 3,515 | 614 | 234 | 234 | 722 |
| 2 | 50 | 5,242 | 916 | 348 | 348 | 807 |
| 3 | 60 | 6,167 | 1,077 | 410 | 410 | 892 |

통찰마다 레벨 1 수치의 13.4%(소수점 이하 버림)가 더해지며, 표의 수치에 포함되어 있다. 의지와 공명은 이 기본 수치에 따로 더해진다.

## 주문

### "아레스보다 강하다."

**1단계**: 단일 공격, 200%의 현실 피해를 줌, 자신의 아드레날린 +1

**2단계**: 단일 공격, 300%의 현실 피해를 줌, 자신의 아드레날린 +2

**3단계**: 단일 공격, 500%의 현실 피해를 줌, 자신의 아드레날린 +4

### "아폴로보다 뛰어나다!"

**1단계**: 광역 공격, 적군 2명에게 120%의 현실 피해를 줌. 치명타 시 자신의 아드레날린 +1

**2단계**: 광역 공격, 적군 2명에게 180%의 현실 피해를 줌. 치명타 시 자신의 아드레날린 +2

**3단계**: 광역 공격, 적군 2명에게 300%의 현실 피해를 줌. 치명타 시 자신의 아드레날린 +4

## 최종 술식: 공포에 타오르는 날

광역 공격, 모든 적군에게 400%의 현실 피해를 줌, 자신은 \[이수의 피\] 1스택 획득, 이번 공격은 \[암살\] 1회로 간주

## 계승

**통찰 0 · 선각**: 열정을 아드레날린으로 교체. 턴 시작 시: 아드레날린 8 도달 시 최종 술식 시전 가능, 시전 시 아드레날린 초기화

**통찰 1 · 피, 혹은 비명**: 턴 시작 시 자신의 아드레날린 +1

**통찰 2 · 피, 혹은 비명Ⅱ**: 전투 진입 시 주는 피해 8% 증가.

**통찰 3 · 피, 혹은 비명Ⅲ**: 아군의 공격 \[암살\] 발동 후 자신의 아드레날린 +1

아군의 공격 \[암살\] 발동 후 다른 아군 중 \[암살\] 캐릭터가 존재할 경우 5% 확률로 최종 술식 시전, 턴마다 최대 1회 발동. 다른 아군 중 카산드라 존재 시 확률 10%까지 증가

| 통찰 | 최대 레벨 | 재료 |
| --- | --- | --- |
| 1 | 40 | 톱니 동전 12,000, 야수의 서 낱장 ×6, 청소 주문 ×4, 멈추지 않는 바퀴 ×4 |
| 2 | 50 | 톱니 동전 30,000, 야수의 서 두루마리 ×8, 액체 전율 ×4, 신성한 은괴 ×3 |
| 3 | 60 | 톱니 동전 120,000, 야수의 서 전권 ×12, 희미한 나방 날개등 ×4, 미스틸테인 ×2 |

## 형상

**형상 1**: **"아레스보다 강하다."** 주문 1/2/3단계 시 주는 현실 피해 240/360/600%까지 증가

**형상 2**: **선각**턴 시작 시 획득하는 아드레날린 2까지 증가

**형상 3**: **"아폴로보다 뛰어나다!"** 주문 1/2/3단계 시 주는 현실 피해 150/225/375%까지 증가

**형상 4**: **공포에 타오르는 날** \[이수의 피\]가 주는 추가 현실 피해가 100%까지 증가

**형상 5**: **공포에 타오르는 날** 주는 현실 피해가 500%까지 증가

## 상태

- **이수의 피**: \[공포에 타오르는 날\] 추가로 80%의 현실 피해를 줌, 최대 5스택 중첩(효과 중첩 가능)
- **암살**: 공격 목표와의 치명타 기술 차이 100당 이번 공격으로 주는 최종 피해 추가로 5% 증가
- **공포에 타오르는 날**: 광역 공격, 모든 적군에게 400%의 현실 피해를 줌, 자신은 \[이수의 피\] 1스택 획득, 이번 공격은 \[암살\]로 간주

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Alexios | 阿利克西欧斯 | 亞歷克西歐斯 | アレクシオス | 알렉시오스 |
