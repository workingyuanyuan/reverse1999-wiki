---
title: "追寻神迹的少女"
description: "追寻神迹的少女是兽与木灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "追寻神迹的少女的技能依关卡而异。"
lastVerified: 2026-12-09
aliases:
  - "She Who Seeks Miracles"
  - "追尋神跡的少女"
  - "神跡を追い求める少女"
  - "기적을 쫓는 소녀"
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
| 灵感 | 兽、木 |
| 创伤类型 | 精神 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 灵感 | 等级 | 生命 | 技能组 |
| --- | --- | --- | --- | --- | --- |
| 第 48 期 EX-7・战斗 2 | 深眠域 | 兽 | 洞悉三45级 | 264,638 | 1 |
| 第 60 期 EX-7・战斗 2 | 深眠域 | 木 | 洞悉三45级 | 304,638 | 2 |

## 简介

> 梦境中,她依然会见到那个看着同伴化为虚无却无能为力的弱小自己.
>
> 梦醒后,她的步伐愈发坚定

## 技能组 1

第 48 期 EX-7・战斗 2・深眠域

### 被动

**追随神迹**：进入战斗时,获得10层【神迹】;回合开始时,若自身不处于【追随神迹】状态,则释放至终的仪式;处于【追随神迹】状态时,累计受到3次至终的仪式攻击后解除【追随神迹】并使自身陷入【呆滞】1回合

### 咒语

**真理之外・1 阶**：单体攻击，造成100%精神创伤;本次攻击附加目标攻击\*50%的本源创伤。

**命运使然・1 阶**：群体攻击，对2名敌方造成100%精神创伤；本次攻击附加目标10%当前生命的本源创伤。

### 至终的仪式

**更具象，更明亮的**：自我强化,进入【追随神迹】状态

## 技能组 2

第 60 期 EX-7・战斗 2・深眠域

### 被动

**追随神迹**：进入战斗时,获得10层【神迹】;回合开始时,若自身不处于【追随神迹】状态,则释放至终的仪式;处于【追随神迹】状态时,累计受到3次至终的仪式攻击后解除【追随神迹】并使自身陷入【呆滞】1回合

### 咒语

**真理之外・1 阶**：单体攻击，造成100%精神创伤;本次攻击附加目标攻击\*50%的本源创伤。

**命运使然・1 阶**：群体攻击，对2名敌方造成100%精神创伤；本次攻击附加目标10%当前生命的本源创伤。

### 至终的仪式

**更具象，更明亮的**：自我强化,进入【追随神迹】状态

## 状态

- **神迹**：达到10/20/30层后,获得\[启程\]\[旅途\]\[权柄\](不可驱散)
- **追随神迹**：受到伤害降低30%.回合开始时,获得5层\[神迹\];回合结束时,释放咒语\[荆棘与虔诚之路\]
- **呆滞**：无法行动,无法获得激情
- **启程**：回合开始时驱散自身负面状态;其他友方濒死时,使其回复50%最大生命,之后失去3层\[神迹\]
- **旅途**：被攻击时,每层\[神迹\]提升2%受创减免
- **权柄**：回合开始时,消耗5层\[神迹\],驱散敌方全体正面状态,并使其失去30%最大生命
- **荆棘与虔诚之路**：群体攻击,对敌方全体造成100%精神创伤,本次攻击附加目标攻击\*25%及当前生命\*5%的本源创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| She Who Seeks Miracles | 追寻神迹的少女 | 追尋神跡的少女 | 神跡を追い求める少女 | 기적을 쫓는 소녀 |
