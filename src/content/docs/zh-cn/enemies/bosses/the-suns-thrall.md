---
title: "太阳的宠臣"
description: "太阳的宠臣是岩灵感首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Sun's Thrall"
  - "太陽的寵臣"
  - "太陽の寵臣"
  - "태양의 충신"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：BossRushController.lua（鬃毛邮报）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/bossrush/controller/BossRushController.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：Activity128Config.lua（鬃毛邮报）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/versionactivity1_4/act128/config/Activity128Config.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 岩 |
| 创伤类型 | 精神 |
| 出现章节 | [鬃毛邮报](/zh-cn/enemies/manes-bulletin/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 太阳的宠臣 | 鬃毛邮报 | 洞悉三60级 | 100,000,000 |

## 简介

> 非现实属类。体型庞大，与多种异象伴生，永不停止吹奏。人们举起双手，迎接太阳王与美好年代的辉光覆盖当下，直至在号角声中融入倒影。
>
> 我们活在这样的年头——城市从天上来，雨向着天空去。下一桩怪事儿会是什么？

## 技能

### 被动

**未褪色的**：受到攻击后，隐匿度-2（每回合至多触发5次）；受到克制攻击后，隐匿度-3（每回合至多触发2次）；免疫控制状态，将其改为隐匿度-10；受到【术具】攻击后，隐匿度-5（每回合至多触发3次）；自身隐匿度清空后，对方获得【目击回合】以及额外分数（获得额外分数最多4次），【目击回合】结束后，隐匿度恢复

**将归来的**：受到主动行动攻击视为被克制；若技能效果获得至少1次提升，则在回合结束时，使自身观测点+1

**尚闪耀的**：回合开始时，移除并赋予敌方全体1层【仰望】状态，若技能效果获得1/2次提升，则回合开始赋予敌方全体2/3层【仰望】；受到攻击后，若攻击者处于【仰望】，赋予敌方全体1层【仰望】状态，之后移除攻击者2层【仰望】状态

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：受到非克制攻击时，获得100%暴击防御；单次受到伤害不超过30段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不在【目击回合】中，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

### 咒语

**夸耀旧日・1 阶**：群体伤害，对敌方全体造成150%精神创伤；命中后若敌人处于【空置】状态，则额外对其造成当前生命值40%的本源创伤并移除其【空置】，否则赋予其【空置】状态；若技能效果获得提升，则创伤倍率提高50%

### 至终的仪式

**复归辉煌之海**：群体伤害，对敌方全体造成250%精神创伤，赋予敌方全体【保守主义】，持续1回合；若技能效果获得2次提升，则【保守主义】改为持续2回合

## 状态

- **术具**：角色标签带有\[术具\]的角色
- **目击回合**：目击回合中，敌方无法主动行动；进入目击回合时，战斗回合上限随着提升
- **仰望**：术法威力-15%，仪式威力-15%，造成本源创伤-15%（无法驱散，至多叠加5层）
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **空置**：会使太阳的宠臣对持有者造成额外本源创伤
- **保守主义**：额外行动时，暴击率降低50%，暴击创伤降低70%

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| The Sun's Thrall | 太阳的宠臣 | 太陽的寵臣 | 太陽の寵臣 | 태양의 충신 |
