---
title: "谨慎的城门郎"
description: "谨慎的城门郎是星灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Cautious Gate Guard"
  - "謹慎的城門郎"
  - "注意深い門番"
  - "신중한 성 문지기"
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
| 木魅山鬼 3 | 回声屿 | 洞悉三1级 | 168,974 |

## 简介

> 恪尽职守的城门郎。
>
> 一把铜打铁铸的好锁，奉承与贿赂无缝可入，只有风可自由进出。

## 技能

### 被动

**威武气概**：受到攻击后获得1层【威风】；行动后,若携带4层以上【威风】,则消耗所有【威风】追加1次攻击

**训马人Ⅰ**：行动后，召唤1匹红尾斑纹马，每回合限生效1次；若自身处于3个及以上【中毒】，则无法进行召唤

**戍卫**：回合开始时，获得2层【顽抗Ⅱ】；自身【控制】移除时，获得2回合【控制免疫】

### 咒语

**武力驱逐・1 阶**：单体攻击，造成180%现实创伤；命中时使目标陷入【谨防】状态；攻击前若目标已处于【谨防】状态，则额外造成40%现实创伤，之后移除【谨防】

**武力驱逐・2 阶**：单体攻击，造成210%现实创伤；命中时使目标陷入【谨防】状态；攻击前若目标已处于【谨防】状态，则额外造成60%现实创伤，之后移除【谨防】

**威武不屈・1 阶**：自我反制，进入【嘲讽】状态2回合；并使自身现实防御提升25%，持续2回合

**威武不屈・2 阶**：自我反制，进入【嘲讽】状态2回合；并使自身现实防御提升35%，持续3回合

### 至终的仪式

**驱以破竹之势**：群体攻击，对敌方全体造成300%现实创伤；并使己方全体造成伤害提升30%，持续2回合

## 状态

- **威风**：增益印记，强化部分咒语效果
- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **顽抗Ⅱ**：被攻击时，受创减免+50%（生效后减少1层，不可驱散）
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **控制免疫**：不会受到【控制】影响（不可驱散）
- **谨防**：减益印记，受到特定攻击时会触发额外效果
- **嘲讽**：吸引敌人注意。受到部分攻击时，会优先成为攻击目标

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Cautious Gate Guard | 谨慎的城门郎 | 謹慎的城門郎 | 注意深い門番 | 신중한 성 문지기 |
