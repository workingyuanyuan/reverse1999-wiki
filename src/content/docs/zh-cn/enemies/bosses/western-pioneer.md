---
title: "西部开拓者"
description: "西部开拓者是木灵感首领，造成现实创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Western Pioneer"
  - "西部開拓者"
  - "西部の開拓者"
  - "서부 개척자"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 木 |
| 创伤类型 | 现实 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 53 期 EX-5・战斗 1 | 深眠域 | 洞悉三10级 | 28,771 |

## 简介

> 深具冒险精神的开拓者。
>
> 这里黄沙漫天，荒无人烟，直到她的到来。

## 技能

### 被动

**百眼神迹**：回合结束时,若【百眼】达到3层,则消耗3层立刻释放一次至终的仪式(每回合最多触发1次);友方退场时,获得3层【百眼】

**荒野豪情**：受到攻击后，释放自身1阶咒语进行反击(每回合最多触发2次)

**撕裂弹**：命中后随机赋予目标【状态异常集合】中的1种，持续2回合

### 咒语

**霰弹礼花・1 阶**：单体攻击,造成200%现实创伤,使己方全体获得【烟雾属性集合】中的1种状态;自身获得1层【百眼】

**目光所指・1 阶**：单体削弱,使目标陷入【缴械】状态2回合;且获得【减益集合】中的2种状态,持续2回合

### 至终的仪式

**线索牵引准星**：单体攻击,造成500%现实创伤;使己方全体获得【烟雾属性集合】中的2种状态,敌方全体获得【减益集合】中的2种状态,持续2回合

## 状态

- **百眼**：回合结束时达到3层,将立刻释放至终的仪式
- **状态异常集合**：共有5种效果：【伤口】，【污染】，【中毒】，【腐蚀】，【流血】（优先赋予未拥有的效果）
- **烟雾属性集合**：包含除生命、暴击技巧外的所有属性提升效果
- **缴械**：无法使用攻击类普通咒语
- **减益集合**：共有6种效果：暴击防御-30%，现实防御-20%，精神防御-20%，【致盲】，【失准】，【裂伤Ⅰ】（优先赋予未拥有的效果）
- **伤口**：被攻击时，额外受到自身攻击\*20%的本源创伤
- **污染**：行动后受到使用者攻击\*20%的本源创伤（可以叠加）
- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **腐蚀**：回合结束时，受到基于持有者当前生命的本源创伤
- **流血**：行动后，受到使用者攻击\*100%的本源创伤
- **致盲**：单体攻击时，创伤加成-30%
- **失准**：群体攻击时，创伤加成-30%
- **裂伤Ⅰ**：被攻击时，额外受到使用者攻击\*20%的本源创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Western Pioneer | 西部开拓者 | 西部開拓者 | 西部の開拓者 | 서부 개척자 |
