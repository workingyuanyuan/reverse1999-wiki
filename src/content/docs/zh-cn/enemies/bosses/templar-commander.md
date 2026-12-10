---
title: "圣殿骑士·长官"
description: "圣殿骑士·长官是岩灵感首领，造成现实创伤，出现于醒梦域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Templar Commander"
  - "聖殿騎士·長官"
  - "テンプル騎士・隊長"
  - "템플 기사단·단장"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：WeekWalk_2HeartResultView.lua（醒梦域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 岩 |
| 创伤类型 | 现实 |
| 出现章节 | [醒梦域](/zh-cn/enemies/lucidscape/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 7 期 EX-4・战斗 1 | 醒梦域 | 洞悉三45级 | 369,170 |

## 简介

> 圣殿骑士团的长官。
>
> 听从他的命令，请马上照办。

## 技能

### 被动

**列邦之中**：【目击值】达到满值时，召唤1个圣殿骑士·兵卒（场上最多存在2名其他友方）

**盟誓**：回合开始时若存在其他友方，则自身获得受到伤害降低20%，持续1回合；

自身退场时，使其他友方获得受到伤害提升50%，持续2回合

**目击值**：受到【刺杀】攻击时，受到伤害提升50%

每回合目击值将会提升

无目击值或者低目击值可以被任意攻击触发【刺杀】；

中目击值或者高目击值受到伤害减少30%；

目击值提升至高时，将获得其最大生命\*30%的【护盾】，【护盾】被击破后目击值清零

### 咒语

**长官所指・1 阶**：单体攻击，造成200%现实创伤，使己方全体造成伤害提升20%，持续2回合

**长官所指・2 阶**：单体攻击，造成300%现实创伤，使己方全体造成伤害提升20%，持续2回合

**长官所向・1 阶**：单体攻击，造成200%现实创伤，使己方全体受到伤害降低20%，持续2回合

**长官所向・2 阶**：单体攻击，造成300%现实创伤，使己方全体受到伤害降低20%，持续2回合

### 至终的仪式

**操纵者的镇压**：群体攻击，对敌方全体造成250%现实创伤，并驱使其他友方进行追击

## 状态

- **目击值**：受到【刺杀】攻击时，受到伤害提升50%

  无目击值或者低目击值可以被任意攻击触发【刺杀】；

  中目击值或者高目击值受到伤害减少30%；

  目击值提升至高时，将获得其最大生命\*30%的【护盾】，【护盾】被击破后目击值清零
- **刺杀**：与攻击目标每差距100点暴击技巧，本次攻击最终造成伤害提升5%
- **护盾**：持续时间内，抵挡一定创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Templar Commander | 圣殿骑士·长官 | 聖殿騎士·長官 | テンプル騎士・隊長 | 템플 기사단·단장 |
