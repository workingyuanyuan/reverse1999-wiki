---
title: "曲娘（首领）"
description: "曲娘（首领）是岩灵感首领，造成现实创伤，出现于回声屿。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Jiu Niangzi (Boss)"
  - "曲娘（首領）"
  - "曲娘（ボス）"
  - "곡랑 (보스)"
  - "Jiu Niangzi"
  - "曲娘"
  - "곡랑"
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
| 星体灾兆 SP-1 | 回声屿 | 洞悉三45级 | 336,000 |

## 技能

### 被动

**存想**：进入战斗时，获得3层【酒浆】；回合结束时，根据己方全体携带【属性提升】【状态增益】【反制】【护盾】【吟诵】的情况获得【酒浆】（每拥有4种不同的以上状态，获得1层【酒浆】，最多获得3层，不足则向下取整）

**尽兴**：受到攻击或治疗后，使自身获得1层【酒浆】；回合开始时，若自身拥有10层及以上的【酒浆】，则自身进入【醉酒】状态1回合

**融雪舞术**：回合开始时，若携带【原浆】，则获得3层【原浆】，否则获得5层【原浆】

**萨满律动**：受到攻击后，失去1层【原浆】；回合结束时，若携带【原浆】，释放至终的仪式

**指上打下**：额外行动造成的伤害提升30%

**协调动作**：行动力+1，释放至终的仪式后，激情+2

### 咒语

**更尽一杯・1 阶**：单体攻击，造成160%现实创伤；若自身处于【酒浆】状态，消耗1-3层随机数量的【酒浆】对目标追加1次现实创伤的攻击；每消耗1层【酒浆】，提升60%现实创伤（消耗1/2/3层【酒浆】的概率为20%/40%/40%）

**更尽一杯・2 阶**：单体攻击，造成240%现实创伤；若自身处于【酒浆】状态，消耗1-3层随机数量的【酒浆】对目标追加1次现实创伤的攻击；每消耗1层【酒浆】，提升60%现实创伤（消耗1/2/3层【酒浆】的概率为20%/40%/40%）

**提中之物・1 阶**：自我吟诵，获得3层【酒浆】和1层【尽兴】，进入【醉意】状态1回合

**提中之物・2 阶**：自我吟诵，获得6层【酒浆】和1层【尽兴】，进入【醉意】状态1回合

### 至终的仪式

**酒与之外的事故**：群体攻击，造成350%现实创伤；若敌人数量在3以下时，每少1人，额外造成100%现实创伤，该效果最多提升200%现实创伤；释放前若自身【酒浆】不少于6层，则消耗6层【酒浆】，使本次攻击穿透率提升100%；释放前若自身【酒浆】少于6层，获得6层【酒浆】和2层【尽兴】

## 状态

- **酒浆**：曲娘的下一次伤害咒语获得强化（效果可叠加，不可驱散）
- **反制**：赋予持续的反制状态，被攻击时触发效果
- **护盾**：持续时间内，抵挡一定创伤
- **醉酒**：行动后，额外对随机敌方释放1次1阶咒语-更尽一杯进行追击
- **原浆**：受创减免+5%，创伤加成+5%，不可驱散，可叠加
- **尽兴**：释放【更尽一杯】时，消耗【酒浆】的最大数量提升1层，最小数量提升1层，不足则消耗全部【酒浆】（生效后减少1层）
- **醉意**：若回合开始时仍处于该吟诵状态，则对生命百分比最低的1名敌方释放1阶的【更尽一杯】（吟诵时无法行动，受到至终的仪式攻击后解除）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Jiu Niangzi | 曲娘 | 曲娘 | 曲娘 | 곡랑 |
