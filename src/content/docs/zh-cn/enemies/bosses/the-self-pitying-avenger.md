---
title: "自我同情者"
description: "自我同情者是首领，造成精神创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "The Self-Pitying Avenger"
  - "自己憐憫者"
  - "자기연민자"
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

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 自我同情者 | 鬃毛邮报 | 洞悉三60级 | 100,000,000 |

## 简介

> 非现实属类，由不可辨别的呼唤构成，于封闭的球体内，传扬的都是自己的回音。
>
> “光荣的、伟大的、先进的、表率的、声势浩大的、永垂不朽的——属于死者的徽章。”
>
> 你要走得更远一些，更远一些。

## 技能

### 被动

**声势浩大**：进入战斗时，获得1层【灵薄体】；回合开始时，每有1层【灵薄体】，获得1层【振声宣告】；回合开始时，若自身技能效果获得2次提升并自身不处于灵感脆弱状态，获得2层【振声宣告】

**捏造助理**：回合结束时，轮流召唤扭曲的观点和躁动的情绪，若不存在友方则改为同时召唤，并失去1层【灵薄体】

**失声**：进入灵感脆弱状态时损失生命，并使敌方【心念动摇】减少1回合，2回合后恢复

回合开始时，若从灵感脆弱中恢复，则将自身灵感薄弱点从星/岩中切换

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**控制免疫**：不会受到【控制】的影响

**再造**：回合开始时，若不处于韧性击破状态，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

**福祉**：单次受到伤害不超过30段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

### 咒语

**一切实现之前・1 阶**：群体攻击，对敌方全体造成200%精神创伤，若技能效果获得1次提升，额外造成100%精神创伤；之后若拥有5层【振声宣告】，则消耗5层【振声宣告】额外追加技能2攻击

**一切遗忘之后・1 阶**：群体攻击，对敌方全体造成150%精神创伤，若技能效果获得1次提升，额外造成100%精神创伤；命中后赋予敌方全体1层【心念动摇】，持续2回合；之后若拥有5层【振声宣告】，则消耗5层【振声宣告】额外追加技能1攻击

### 至终的仪式

**齐步向明天**：群体攻击，对敌方全体造成400%精神创伤，消耗所有的【灵薄体】，每一层提高100%创伤倍率并赋予敌方全体2层【心念动摇】，持续2回合；之后获得1层【灵薄体】，若技能效果获得2次提升，则改为获得2层【灵薄体】

## 状态

- **灵薄体**：抗暴率+40%，暴击防御+40%，受到本源创伤降低40%（不可驱散，至多叠加2层）
- **振声宣告**：叠加至5层后，自我同情者会追加额外攻击（至多叠加5层）
- **心念动摇**：回合结束时失去10%最大生命（无法驱散，最多叠加5层，每层独立计算持续时间，每回合1次，受到治疗咒语影响后减少1回合）
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| The Self-Pitying Avenger | 自我同情者 | 自我同情者 | 自己憐憫者 | 자기연민자 |
