---
title: "杻阳之兽·阳"
description: "杻阳之兽·阳是星灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Beast of Niuyang · Yang"
  - "杻陽之獸·陽"
  - "杻陽の獣・陽"
  - "축양의 야수·양"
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
| 灵感 | 星 |
| 创伤类型 | 现实 |
| 出现章节 | [回声屿](/zh-cn/enemies/isle-of-echoes/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 木魅山鬼 10 | 回声屿 | 洞悉三40级 | 308,337 |

## 简介

> 形貌近似神话野兽的造物。
>
> 千万岁月之中，火光与炊烟里的人们终获了火种，从此筑造了它的祠殿。

## 技能

### 被动

**自动反击Ⅱ**：受创减免提升40%，受到本源创伤提升40%；作为主目标，受到1/2阶咒语攻击后，使用1阶【踏火而去】进行反击；

**烈火灼身**：受到1/2/3阶咒语攻击时，自身获得2/1/0激情，伤害来源获得0/1/2激情

**活性关节**：攻击时，创伤加成提升30%；若自身处于3个及以上【中毒】，攻击时，创伤加成降低60%；

### 咒语

**踏火而去・1 阶**：单体攻击，造成180%现实创伤；若目标处于【炽热】状态，则使目标陷入【缴械】状态1回合

**踏火而去・2 阶**：单体攻击，造成210%现实创伤；若目标处于【炽热】状态，则使目标陷入【缴械】状态1回合

**尾焰不熄・1 阶**：群体攻击，对2名敌方造成120%现实创伤；若目标处于【炽热】状态，则使目标获得1层【脆弱】

**尾焰不熄・2 阶**：群体攻击，对2名敌方造成140%现实创伤；若目标处于【炽热】状态，则使目标获得1层【脆弱】

### 至终的仪式

**将燃于世的火种**：群体攻击，对敌方全体造成300%现实创伤；命中时使目标获得2层【炽热】

## 状态

- **踏火而去**：单体攻击，造成180%现实创伤；若目标处于【炽热】状态，则使目标陷入【缴械】状态1回合
- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **炽热**：攻击+5%,回合结束时受到自身最大生命8%的本源创伤(效果可叠加，对杻阳之兽·阴使用咒语后移除)
- **缴械**：无法使用攻击类普通咒语
- **脆弱**：被攻击时，受创减免-50%（生效后减少1层）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Beast of Niuyang · Yang | 杻阳之兽·阳 | 杻陽之獸·陽 | 杻陽の獣・陽 | 축양의 야수·양 |
