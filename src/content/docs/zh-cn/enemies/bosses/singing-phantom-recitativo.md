---
title: "歌灵魅影·轻吟调"
description: "歌灵魅影·轻吟调是灵灵感首领，造成精神创伤，出现于 6TH。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Singing Phantom - Recitativo"
  - "歌靈魅影·輕吟調"
  - "オペラ座の霊・詠唱"
  - "오페라의 유령·속삭임"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium，commit 32bb097：主线关卡的顺序（关卡代号）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 灵 |
| 创伤类型 | 精神 |
| 出现章节 | [6TH 今夜星光灿烂](/zh-cn/enemies/6th/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 6TH-24 | 故事模式 | 洞悉三1级 | 43,146 |
| 6TH-24 | 厄险模式 | 洞悉三30级 | 48,573 |

## 简介

> 那歇斯底里之人，所唤可怜可吟之灵。
>
> 开幕之时，她遮住面容，令世人无迹可寻；她双目虔诚，为陶醉而陶醉，为哀号而哀号。

## 技能

### 被动

**控制免疫**：不会受到【控制】的影响

**连续行动Ⅰ**：行动点+1

**仇恨之火**：被攻击后，自身和伤害来源获得3层【燃烧】；若此咒语为2/3阶则自身额外获得5层【燃烧】。

**心灵余烬**：被攻击时受到伤害降低50%。回合开始时，若自身【燃烧】层数达到30层，则陷入【余烬】状态2回合，同时驱散己方术阵及敌方全体的【状态异常】

**凄美腔调**：进入战斗及之后每4回合开始时，布设术阵【凄美开幕】。回合结束时进行一次群体攻击：对敌方全体造成150%现实创伤，攻击后赋予目标1层【冰焰】

### 咒语

**美妙将临・1 阶**：单体攻击，造成150%现实创伤；攻击后赋予目标2层【冰焰】

**舞蝶如梦・1 阶**：群体攻击，对2名敌方造成100%现实创伤；攻击后赋予目标1层【冰焰】

### 至终的仪式

**满园鲜花凋零**：群体攻击，对敌方全体造成200%现实创伤；攻击后赋予目标3层【冰焰】

## 状态

- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **燃烧**：受到治疗效果降低15%（效果不叠加)；回合结束时受到基于携带者攻击\*4%的本源创伤（效果可叠加，最多可叠加30层，多层燃烧仅视为1个【状态异常】，生效后扣除一半层数)
- **余烬**：无法行动，受到伤害提升100%，不会获得【燃烧】。回合结束时受到自身攻击\*120%的本源创伤
- **凄美开幕**：敌方角色回合开始时获得2层【冰焰】
- **冰焰**：受到本源创伤提升10%（可以叠加）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Singing Phantom - Recitativo | 歌灵魅影·轻吟调 | 歌靈魅影·輕吟調 | オペラ座の霊・詠唱 | 오페라의 유령·속삭임 |
