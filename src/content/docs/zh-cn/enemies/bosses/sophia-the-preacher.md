---
title: "传道者·苏菲亚"
description: "传道者·苏菲亚是灵灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Sophia the Preacher"
  - "傳道者·蘇菲亞"
  - "伝道者・ソフィア"
  - "전도자·소피아"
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
| 灵感 | 灵 |
| 创伤类型 | 精神 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 55 期 EX-7・战斗 1 | 深眠域 | 洞悉三45级 | 736,531 |

## 简介

> 曾经熟稔的面孔变得陌生。
>
> 而今，重新论及“选择”，于你，于她，似乎已不再重要。

## 技能

### 被动

**圣像的庇佑**：回合开始时，随机获得【现实庇佑】【精神庇佑】中的1种状态。【无理数的升华】消失时，失去50%最大生命

**控制适应**：回合结束时，若自身处于【控制】状态，则获得3回合【控制免疫】

**过往痛楚**：【无理数的升华】状态下，攻击后随机赋予目标【状态异常集合】中的1种，持续1回合

### 咒语

**摒弃过去・1 阶**：单体攻击，造成100%精神创伤;本次攻击附加目标攻击\*30%的本源创伤。若自身处于【无理数的升华】状态，本次攻击赋予目标1层【麻痹】

**摒弃过去・2 阶**：单体攻击，造成120%精神创伤;本次攻击附加目标攻击\*40%的本源创伤。若自身处于【无理数的升华】状态，本次攻击赋予目标1层【麻痹】

**聆听心声・1 阶**：群体攻击，对2名敌方造成100%精神创伤；本次攻击附加目标6%当前生命的本源创伤。若自身处于【无理数的升华】状态，本次攻击赋予目标1层【虚弱】

**聆听心声・2 阶**：群体攻击，对2名敌方造成120%精神创伤；本次攻击附加目标8%当前生命的本源创伤。若自身处于【无理数的升华】状态，本次攻击赋予目标1层【虚弱】

### 至终的仪式

**她所“信仰”之物**：自我强化，获得【无理数的升华】状态

## 状态

- **现实庇佑**：受到现实创伤后进行反击，受到精神创伤被驱散
- **精神庇佑**：受到精神创伤后进行反击，受到现实创伤被驱散
- **无理数的升华**：抵挡自身最大生命\*50%的伤害。行动点+1，但无法获得激情，回合结束时进行一次群体攻击（不可驱散，不和护盾叠加）
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **控制免疫**：不会受到【控制】影响（不可驱散）
- **状态异常集合**：共有5种效果：【伤口】，【污染】，【中毒】，【腐蚀】，【流血】（优先赋予未拥有的效果）
- **麻痹**：叠加到2层时，变为眩晕或使已存在的眩晕持续时间+1
- **虚弱**：攻击时，创伤加成-25%（生效后减少1层）
- **伤口**：被攻击时，额外受到自身攻击\*20%的本源创伤
- **污染**：行动后受到使用者攻击\*20%的本源创伤（可以叠加）
- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **腐蚀**：回合结束时，受到基于持有者当前生命的本源创伤
- **流血**：行动后，受到使用者攻击\*100%的本源创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Sophia the Preacher | 传道者·苏菲亚 | 傳道者·蘇菲亞 | 伝道者・ソフィア | 전도자·소피아 |
