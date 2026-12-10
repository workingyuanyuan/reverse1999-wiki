---
title: "毁灭的履带"
description: "毁灭的履带是星灵感首领，造成现实创伤，出现于鬃毛邮报。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Caterpillar of Destruction"
  - "毀滅的履帶"
  - "破滅の履帯"
  - "괴멸의 궤도"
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
| 灵感 | 星 |
| 创伤类型 | 现实 |
| 出现章节 | [鬃毛邮报](/zh-cn/enemies/manes-bulletin/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 毁灭的履带 | 鬃毛邮报 | 洞悉三60级 | 100,000,000 |

## 技能

### 被动

**超脱**：主动行动后，观测点+1，观测点满后，释放至终的仪式

**福祉**：受到非克制攻击时，获得100%暴击防御；单次受到伤害不超过30段生命；若已损失20/40/100段生命，受到的本源创伤降低30%/60%/90%，获得20%/40%/60%最终免伤，获得0%/40%/60%最终增伤；之后每损失100段生命，获得5%最终减伤，10%最终增伤（最多获得6次）；若已损失40/100段生命，自身效果获得1次/2次提升

**再造**：回合开始时，若不在【目击回合】中，获得1层【再造·新】，并同步所有本方单位；11回合及之后，自身额外获得2层【再造·威力】

**硝烟雨**：受到攻击后，隐匿度-2（每回合至多触发5次）；受到克制攻击后，隐匿度-3（每回合至多触发2次）；免疫控制状态，将其改为隐匿度-10；受到群体攻击且为克制攻击后，隐匿度-2（每回合至多触发6次）；自身隐匿度清空后，对方获得【目击回合】以及额外分数（获得额外分数最多4次），【目击回合】结束后，隐匿度恢复

**增援**：回合开始时，召唤2名毁灭的信徒；自身能力获得至少1次提升时，改为召唤1名毁灭的信徒和1名毁灭的猎犬。友军退场时获得【不甘咆哮】，叠加至8层时获得【暴露】，并移除当前最高级别的【强化弹头】

**战壕掩护**：受到非克制的单体攻击时，受创减免提升25%；回合开始时，获得1层【掩护】；自身能力获得2次提升时，额外获得1层【掩护】

### 咒语

**火力覆盖・1 阶**：群体攻击，对全体敌方造成200%现实创伤

自身能力获得至少1次提升时，额外造成80%现实创伤；

自身能力获得2次提升时，获得1层【快速装填】

**无尽弹药・1 阶**：自我吟诵，获得吟诵状态并按顺序装填1种【强化弹头】；

自身能力获得至少1次提升时，赋予我方全体1层【掩护】

### 至终的仪式

**战争轰鸣曲**：群体攻击，对2名敌方目标造成450%的现实创伤，若目标处于【状态异常】【控制】中，则额外造成目标20%最大生命值的本源伤害；

自身能力获得至少1次提升时，额外造成150%现实创伤且移除目标的【掩护】；

自身能力获得2次提升时，本次攻击获得50%创伤加成

## 状态

- **目击回合**：目击回合中，敌方无法主动行动；进入目击回合时，战斗回合上限随着提升
- **再造·新**：术法威力+5%，仪式威力+5%，受创减免+5%（效果可叠加，不可驱散）
- **再造·威力**：术法威力+5%，仪式威力+5%（效果可叠加，不可驱散）
- **不甘咆哮**：叠加至8层时获得【暴露】，并解除当前最高级别的【强化弹头】
- **暴露**：获得时驱散携带的【掩护】，受创减免-70%
- **强化弹头**：共有4种：【强化弹头Ⅰ】【强化弹头Ⅱ】【强化弹头Ⅲ】【强化弹头Ⅳ】；装填时低级弹头优先，移除时高级弹头优先
- **掩护**：获得时驱散携带的【暴露】，每层受创减免+30%，受击后减少1层，最多可叠加3层
- **快速装填**：回合结束时，释放1次【无尽弹药】(效果可叠加，不可驱散，最多叠加2层)
- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **强化弹头Ⅰ**：攻击后，使目标受创减免降低20%，持续2回合；释放至终的仪式后移除该弹头
- **强化弹头Ⅱ**：攻击后，赋予目标1层【虚弱】；释放至终的仪式后移除该弹头
- **强化弹头Ⅲ**：攻击后，赋予目标1层【麻痹】；释放至终的仪式后移除该弹头
- **强化弹头Ⅳ**：攻击时，自身穿透率+30%；释放至终的仪式后移除该弹头
- **无尽弹药**：自我吟诵，获得吟诵状态并按顺序装填1种【强化弹头】；

  自身能力提升1次时，赋予我方全体1层【掩护】
- **虚弱**：攻击时，创伤加成-25%（生效后减少1层）
- **麻痹**：叠加到2层时，变为眩晕或使已存在的眩晕持续时间+1

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Caterpillar of Destruction | 毁灭的履带 | 毀滅的履帶 | 破滅の履帯 | 괴멸의 궤도 |
