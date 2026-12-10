---
title: "重塑之手·阿尼姆斯"
description: "重塑之手·阿尼姆斯是智灵感首领，造成现实创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Manus Vindictae - Animus"
  - "アニムス"
  - "재건의 손·아니무스"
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
| 灵感 | 智 |
| 创伤类型 | 现实 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 52 期 EX-7・战斗 2 | 深眠域 | 洞悉三45级 | 374,263 |

## 简介

> 将重塑之手理念贯彻始终的忠实使徒。
>
> 她冷静克制、她深谋远虑；她忠于复苏之母，是其最初的侍奉者之一；她将自己的一生献给了这片冰原。
>
> 只不过，无人见证她的血与泪，而更多人只会把她的提点视作久居南极者的狂人絮语。

## 技能

### 被动

**盲从**：回合结束时，赋予自身【颂祷】状态，持续1回合；受到单体至终的仪式攻击后，失去【颂祷】状态

**乐园回响**：回合开始时，赋予随机敌方目标【乐园回响】状态1回合；回合结束时，此目标每拥有2种或2层【状态异常】，对其使用一次【守护圣所】，每回合最多触发3次

### 咒语

**守护圣所・1 阶**：单体攻击，造成200%现实创伤；【颂祷】状态下额外使目标受到伤害提升20%，持续2回合

**守护圣所・2 阶**：单体攻击，造成250%现实创伤；【颂祷】状态下额外使目标受到伤害提升20%，持续2回合

**统筹仪式・1 阶**：群体攻击，对2名敌方造成150%现实创伤；随机赋予目标【状态异常集合】中的2种，持续2回合；【颂祷】状态下额外随机赋予目标【状态异常集合】中的1种，持续2回合

**统筹仪式・2 阶**：群体攻击，对2名敌方造成225%现实创伤；随机赋予目标【状态异常集合】中的3种，持续2回合；【颂祷】状态下额外随机赋予目标【状态异常集合】中的1种，持续2回合

### 至终的仪式

**“永远”的门徒**：群体增强，赋予己方全体【颂祷】状态，持续3回合

## 状态

- **颂祷**：主动使用普通咒语时，有50%概率额外释放一次，视为额外行动
- **乐园回响**：受到阿尼姆斯标记，回合结束时根据自身携带【状态异常】数量受到阿尼姆斯的攻击，不可驱散（最多触发3次）
- **守护圣所**：单体攻击，造成200%现实创伤；【颂祷】状态下额外使目标受到伤害提升20%，持续2回合
- **状态异常集合**：共有5种效果：【伤口】，【污染】，【中毒】，【腐蚀】，【流血】（优先赋予未拥有的效果）
- **伤口**：被攻击时，额外受到自身攻击\*20%的本源创伤
- **污染**：行动后受到使用者攻击\*20%的本源创伤（可以叠加）
- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **腐蚀**：回合结束时，受到基于持有者当前生命的本源创伤
- **流血**：行动后，受到使用者攻击\*100%的本源创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Manus Vindictae - Animus | 重塑之手·阿尼姆斯 | 重塑之手·阿尼姆斯 | アニムス | 재건의 손·아니무스 |
