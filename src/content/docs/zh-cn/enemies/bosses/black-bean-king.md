---
title: "黑豆之王"
description: "黑豆之王是智与星灵感首领，造成精神创伤，出现于 7TH 与深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "黑豆之王的技能依关卡而异。"
lastVerified: 2026-12-09
aliases:
  - "Black Bean King"
  - "黒豆キング"
  - "검은 콩의 왕"
sources:
  - title: "re1999-data，中国大陆版客户端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：CharacterDataConfig.lua（敌人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global，国际版客户端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json与各语言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium，commit 32bb097：主线关卡的顺序（关卡代号）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 项目 | 内容 |
| --- | --- |
| 灵感 | 智、星 |
| 创伤类型 | 精神 |
| 出现章节 | [7TH 孤独之歌](/zh-cn/enemies/7th/)、[深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 灵感 | 等级 | 生命 | 技能组 |
| --- | --- | --- | --- | --- | --- |
| 7TH-12 | 故事模式 | 智 | 洞悉二50级 | 41,707 | 1 |
| 7TH-12 | 厄险模式 | 智 | 洞悉三30级 | 62,605 | 1 |
| 第 31 期 EX-6・战斗 2 | 深眠域 | 星 | 洞悉三20级 | 120,547 | 2 |
| 第 32 期 EX-6・战斗 2 | 深眠域 | 星 | 洞悉三20级 | 120,547 | 2 |

## 简介

> 禁忌的具象化，来自“切勿吃豆子”的律条。
>
> 在此，国王高踞于座。它是愚笨、似曾相识的，但更是权威、难以撼动的。你仅有一个方法通过它。

## 技能组 1

7TH-12・故事模式、7TH-12・厄险模式

### 被动

**豆谷盛宴**：进入战斗及回合结束时，使随机敌方单体陷入【厌豆情结】状态1回合；其他友方退场时，失去50%最大生命

**黑豆壳**：被精神攻击时，受到伤害降低30%且使伤害来源获得1层【豆类过敏】

### 咒语

**喷喷威权・1 阶**：单体攻击，造成200%精神创伤；本次攻击穿透率提升50%

**粒粒制裁・1 阶**：群体攻击，对2名敌方造成150%精神创伤；本次攻击穿透率提升50%

### 至终的仪式

**牢牢紧锁的唇齿**：群体攻击，对敌方全体造成300%精神创伤；若目标处于【强豆类过敏】状态，则使其【眩晕】2回合

## 技能组 2

第 31 期 EX-6・战斗 2・深眠域、第 32 期 EX-6・战斗 2・深眠域

### 被动

**豆谷盛宴**：进入战斗及回合结束时，使随机敌方单体陷入【厌豆情结】状态1回合；其他友方退场时，失去50%最大生命

**黑豆壳**：被精神攻击时，受到伤害降低30%且使伤害来源获得1层【豆类过敏】

### 咒语

**喷喷威权・1 阶**：单体攻击，造成200%精神创伤；本次攻击穿透率提升50%

**粒粒制裁・1 阶**：群体攻击，对2名敌方造成150%精神创伤；本次攻击穿透率提升50%

### 至终的仪式

**牢牢紧锁的唇齿**：群体攻击，对敌方全体造成300%精神创伤；若目标处于【强豆类过敏】状态，则使其【眩晕】2回合

## 状态

- **厌豆情结**：无法获得激情，每次行动后激情-1
- **豆类过敏**：造成伤害降低5%，受到伤害提升5%；叠加5层后变为【强豆类过敏】
- **强豆类过敏**：造成伤害降低25%，受到伤害提升25%，每次行动后受到15%当前生命的本源创伤（不可驱散，不再获得【豆类过敏】）
- **眩晕**：无法行动

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Black Bean King | 黑豆之王 | 黑豆之王 | 黒豆キング | 검은 콩의 왕 |
