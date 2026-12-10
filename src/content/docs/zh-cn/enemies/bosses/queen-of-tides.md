---
title: "潮汐女王"
description: "潮汐女王是岩灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Queen of Tides"
  - "潮汐の女王"
  - "조석의 여왕"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：TowerConfig.lua（回声屿）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：TowerEpisodeMo.lua（回声屿）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 岩 |
| 创伤类型 | 现实 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 星体灾兆 SP-2 | 回声屿 | 洞悉三50级 | 574,101 |

## 简介

> 流淌着蓝色血液的永生者.
>
> 传说她曾与海洋中的未知存在进行交易,获得了永恒的生命;至于代价,无人知晓,亦无人关注

## 技能

### 被动

**百岁孤独**：免疫【流血】【腐蚀】【中毒】；每回合开始时，赋予自身1层【长生之血】：造成伤害提升3%，受创回复提升3%（不可驱散，效果可叠加，最多叠加5层）

**潮起潮落**：生命高于50%,攻击时穿透率提升25%;生命低于50%,攻击时吸血率提升25%.至终的仪式攻击时获得的穿透率/吸血率加倍

**海洋活力**：每次行动后,获得2层【海洋活力】;回合结束时,每失去15%最大生命,获得1层【海洋活力】.受到暴击后,消耗1层【海洋活力】,使自身激情+1

**连续行动Ⅰ**：行动点+1

### 咒语

**活力手袋・1 阶**：单体攻击,造成200%现实创伤;本次攻击附加自身50%攻击的本源创伤

**古董贝扇・1 阶**：群体攻击,对2名敌方造成150%现实创伤;本次攻击附加自身30%攻击的本源创伤

### 至终的仪式

**埃克塞特的奇闻**：群体攻击,对敌方全体造成300%现实创伤,本次攻击吸血率提升30%

## 状态

- **流血**：行动后，受到使用者攻击\*100%的本源创伤
- **腐蚀**：回合结束时，受到基于持有者当前生命的本源创伤
- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **长生之血**：少量提升创伤加成和受创回复
- **海洋活力**：造成本源创伤提升10%,受创减免提升10%;驱散并免疫\[控制\]状态(最多叠加8层,不可驱散)
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Queen of Tides | 潮汐女王 | 潮汐女王 | 潮汐の女王 | 조석의 여왕 |
