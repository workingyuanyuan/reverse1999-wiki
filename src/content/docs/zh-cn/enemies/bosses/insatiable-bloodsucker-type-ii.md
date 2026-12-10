---
title: "急性猩红症·Ⅱ型"
description: "急性猩红症·Ⅱ型是首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "急性猩红症·Ⅱ型的技能依关卡而异。"
lastVerified: 2026-12-09
aliases:
  - "Insatiable Bloodsucker Type II"
  - "急性猩紅症·Ⅱ型"
  - "急性渇血症・Ⅱ型"
  - "급성 선홍증·Ⅱ형"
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
| 灵感 | — |
| 创伤类型 | 精神 |
| 出现章节 | [鬃毛邮报](/zh-cn/enemies/manes-bulletin/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 | 技能组 |
| --- | --- | --- | --- | --- |
| 急性猩红症·Ⅱ型 | 鬃毛邮报 | 洞悉三60级 | 200,000,000 | 1 |
| 急性猩红症·Ⅱ型 | 鬃毛邮报活动模式 | 洞悉三60级 | 200,000,000 | 2 |

## 简介

> “久未谋面的叔叔给我寄来了一封舞会邀请函，还有一颗沾满血迹的獠牙。我是否应该前往他那所偏僻的庄园？”
>
> 在理想的泥泞中跋涉许久，发现自己早已走上了岔路。

## 技能组 1

急性猩红症·Ⅱ型・鬃毛邮报

### 被动

**满席夜宴**：回合开始时，移除自身所有【猩红卫护】并赋予敌方全体同等层数的【中毒】（回合结束时受到使用者攻击\*30%的本源创伤，持续2回合），之后获得3层【猩红卫护】，若技能效果获得1/2次提升，则额外获得1/3层【猩红卫护】；自身受到攻击后，移除自身1层【猩红卫护】

**无尽子嗣**：释放至终的仪式后，召唤2名渴血患者·Ⅱ型（数量最大为2），若技能效果获得2次提升，则召唤更强的渴血患者·Ⅱ型；回合开始时，每有1名己方其它单位，获得1层【安定】

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：单次受到伤害不超过60段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不处于韧性击破状态，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

**控制免疫**：不会受到【控制】的影响

### 咒语

**猩红浸润・1 阶**：单体攻击，造成200%精神创伤，并为目标赋予2层【溶血】；若技能效果获得提升，则创伤倍率提高100%

**初拥之礼・1 阶**：群体攻击，对敌方全体造成150%精神创伤，为目标赋予1层【溶血】；若技能效果获得提升，则创伤倍率提高50%

### 至终的仪式

**血裔赴宴之时**：群体攻击，对敌方全体造成200%精神创伤，每有1名己方其他单位，赋予自身一层【造血】；之后使自身现实防御、精神防御降低40%，持续1回合；若技能效果获得2次提升，则创伤倍率提高100%

## 技能组 2

急性猩红症·Ⅱ型・鬃毛邮报活动模式

### 被动

**满席夜宴**：回合开始时，移除自身所有【猩红卫护】并赋予敌方全体同等层数的【中毒】（回合结束时受到使用者攻击\*30%的本源创伤，持续2回合），之后获得3层【猩红卫护】，若技能效果获得1/2次提升，则额外获得1/3层【猩红卫护】；自身受到攻击后，移除自身1层【猩红卫护】

**无尽子嗣**：释放至终的仪式后，召唤2名渴血患者·Ⅱ型（数量最大为2），若技能效果获得2次提升，则召唤更强的渴血患者·Ⅱ型；回合开始时，每有1名己方其它单位，获得1层【安定】

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：单次受到伤害不超过60段生命；若已损失30/60/120段生命，受到的本源创伤降低30%/60%/96%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失80段生命，获得5%最终减伤，10%最终增伤（最多获得7次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不处于韧性击破状态，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

**控制免疫**：不会受到【控制】的影响

### 咒语

**猩红浸润・1 阶**：单体攻击，造成200%精神创伤，并为目标赋予2层【溶血】；若技能效果获得提升，则创伤倍率提高100%

**初拥之礼・1 阶**：群体攻击，对敌方全体造成150%精神创伤，为目标赋予1层【溶血】；若技能效果获得提升，则创伤倍率提高50%

### 至终的仪式

**血裔赴宴之时**：群体攻击，对敌方全体造成200%精神创伤，每有1名己方其他单位，赋予自身一层【造血】；之后使自身现实防御、精神防御降低40%，持续1回合；若技能效果获得2次提升，则创伤倍率提高100%

## 状态

- **猩红卫护**：受到普通咒语攻击时，抗暴率+10%，受创减免+10%（不可驱散，可叠加）
- **中毒**：回合结束时，受到基于释放者攻击的本源创伤（可以叠加）
- **安定**：被精神创伤攻击时，受创减免+30%（生效后减少1层）
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **溶血**：创伤加成-20%，受创减免-10%，造成的本源创伤-20%（最多叠加10层）
- **造血**：创伤加成+5%，术法威力+5%（不可驱散，可叠加）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Insatiable Bloodsucker Type II | 急性猩红症·Ⅱ型 | 急性猩紅症·Ⅱ型 | 急性渇血症・Ⅱ型 | 급성 선홍증·Ⅱ형 |
