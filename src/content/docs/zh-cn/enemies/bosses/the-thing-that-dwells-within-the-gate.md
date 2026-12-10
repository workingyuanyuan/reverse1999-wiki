---
title: "“门”中物"
description: "“门”中物是木灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Thing That Dwells Within the \"Gate\""
  - "“門”中物"
  - "「扉」の中にあるもの"
  - "‘문’ 너머의 존재"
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
| 创伤类型 | 精神 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 52 期 EX-7・战斗 1 | 深眠域 | 洞悉三45级 | 470,468 |
| 第 52 期 EX-7・战斗 1 | 深眠域 | 洞悉三45级 | 470,468 |

## 简介

> 亘久岁月中，自“门”内壁分离的“新生儿”。
>
> 似血肉，会呼吸，它们笨拙地模仿着人类的一举一动，它们能“消化”一切，于它们而言，“融合”便是最好的“学习”。

## 技能

### 被动

**门中幻象**：回合结束时，回复自身最大生命20%的生命；受到攻击后，赋予自身3层【燃烧】（每回合至多2次）

**焚身之苦**：受到攻击时，每层【燃烧】使自身暴击防御-3%

### 咒语

**溶解・1 阶**：单体攻击，造成180%精神创伤；若生命值百分比高于50%，失去5%最大生命值，额外造成50%精神创伤

**溶解・2 阶**：单体攻击，造成200%精神创伤；若生命值百分比高于50%，失去5%最大生命值，额外造成80%精神创伤

**派生・1 阶**：群体攻击，对2名敌方造成150%精神创伤；并赋予目标1层【蚀骨】

**派生・2 阶**：群体攻击，对2名敌方造成225%精神创伤；并赋予目标2层【蚀骨】

### 至终的仪式

**血肉所铸就的**：群体攻击，对敌方全体造成400%精神创伤；若主目标处于【蚀骨】状态，本次攻击吸血率提升20%

## 状态

- **燃烧**：受到治疗效果降低15%（效果不叠加)；回合结束时受到基于携带者攻击\*4%的本源创伤（效果可叠加，最多可叠加30层，多层燃烧仅视为1个【状态异常】，生效后扣除一半层数)
- **蚀骨**：回合结束时受到使用者攻击\*5%的本源创伤（可以叠加）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| The Thing That Dwells Within the "Gate" | “门”中物 | “門”中物 | 「扉」の中にあるもの | ‘문’ 너머의 존재 |
