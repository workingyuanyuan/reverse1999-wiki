---
title: "신중한 성 문지기"
description: "신중한 성 문지기는 메아리의 섬에 등장하며 현실 피해를 주는 천체 영감 보스다."
appliesTo: "리버스: 1999, 글로벌 클라이언트 111.0.1077(3.9 버전)와 중국 본토 클라이언트 113.0.1422(4.1 버전)"
caveat: "레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다."
lastVerified: 2026-12-09
aliases:
  - "Cautious Gate Guard"
  - "謹慎的城門郎"
  - "谨慎的城门郎"
  - "注意深い門番"
sources:
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: CharacterDataConfig.lua(적의 HP)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerConfig.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data, 중국 본토 클라이언트 113.0.1422: TowerEpisodeMo.lua(메아리의 섬)"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global, 글로벌 클라이언트 111.0.1077: episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json 및 각 언어의 텍스트"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 항목 | 내용 |
| --- | --- |
| 영감 | 천체 |
| 피해 유형 | 현실 |
| 등장 챕터 | [메아리의 섬](/ko/enemies/isle-of-echoes/) |

## 스테이지

| 스테이지 | 모드 | 레벨 | HP |
| --- | --- | --- | --- |
| 산귀 3 | 메아리의 섬 | 통찰III 1레벨 | 168,974 |

## 소개

> 자신의 본분에 최선을 다하는 문지기.
>
> 구리와 쇠로 만든 좋은 자물쇠에는 아첨과 뇌물이 들어갈 틈은 없고, 오직 바람만 자유롭게 드나들 뿐이다.

## 스킬

### 패시브

**무서운 기개**: 공격받은 후 \[늠름\] 1스택 획득. 행동 후 \[늠름\]을 4스택 이상 보유한 경우 모든 \[늠름\]을 소모하여 1회 공격 추가.

**말 조련사Ⅰ**: 행동 후 붉은 꼬리 얼룩무늬 말 1마리 소환, 턴마다 최대 1회 적용. 자신이 3개 이상의 \[중독\] 상태를 보유한 경우, 소환 불가

**경호**: 턴 시작 시 \[완강한 저항Ⅱ\] 2스택 획득. 자신의 \[제어\] 제거 시 2턴간 \[제어 면역\] 획득

### 주문

**무력 추적 · 1단계**: 단일 공격, 180%의 현실 피해를 줌. 명중 시 목표가 \[방비\] 상태에 빠짐. 공격 전 목표가 이미 \[방비\] 상태일 경우 40%의 현실 피해를 추가로 주고, 이후 \[방비\] 제거.

**무력 추적 · 2단계**: 단일 공격, 210%의 현실 피해를 줌. 명중 시 목표가 \[방비\] 상태에 빠짐. 공격 전 목표가 이미 \[방비\] 상태일 경우 60%의 현실 피해를 추가로 주고, 이후 \[방비\] 제거.

**불굴의 위엄 · 1단계**: 자신 카운터, 2턴간 \[도발\] 상태 진입. 자신의 현실 방어 25% 증가, 2턴간 지속.

**불굴의 위엄 · 2단계**: 자신 카운터, 2턴간 \[도발\] 상태 진입. 자신의 현실 방어 35% 증가, 3턴간 지속.

### 최종 술식

**파죽지세의 축출**: 광역 공격, 모든 적군에게 300%의 현실 피해를 줌. 모든 아군이 주는 피해 30% 증가, 2턴간 지속.

## 상태

- **늠름**: 버프 각인, 일부 주문 효과 강화.
- **중독**: 턴 종료 시 사용자 공격에 따른 고정 피해를 받음(중첩 가능)
- **완강한 저항Ⅱ**: 공격받을 시 피해 감면 +50%(적용 후 1스택 감소, 해제 불가)
- **제어**: 기절, 석화, 악몽, 빙결, 무장 해제, 침묵, 봉인 등 캐릭터의 행동을 제한하는 효과.
- **제어 면역**: \[제어\]의 영향을 받지 않음(해제 불가)
- **방비**: 디버프 각인, 특정 공격을 받을 시 추가 효과 발동.
- **도발**: 적의 주의를 끌어 일부 공격을 받을 시 우선 공격 목표가 됨

## 이름

| 영어 | 간체 중국어 | 번체 중국어 | 일본어 | 한국어 |
| --- | --- | --- | --- | --- |
| Cautious Gate Guard | 谨慎的城门郎 | 謹慎的城門郎 | 注意深い門番 | 신중한 성 문지기 |
