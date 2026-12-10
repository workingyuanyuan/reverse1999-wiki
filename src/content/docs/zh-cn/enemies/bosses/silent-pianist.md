---
title: "缄默钢琴师"
description: "缄默钢琴师是灵灵感首领，造成精神创伤，出现于深眠域。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "等级与生命依关卡而定：同一首领在其他关卡或模式的数值不同。"
lastVerified: 2026-12-09
aliases:
  - "Silent Pianist"
  - "緘默鋼琴師"
  - "沈黙のピアニスト"
  - "침묵의 피아니스트"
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
| 灵感 | 灵 |
| 创伤类型 | 精神 |
| 出现章节 | [深眠域](/zh-cn/enemies/limbo/) |

## 关卡

| 关卡 | 模式 | 等级 | 生命 |
| --- | --- | --- | --- |
| 第 49 期 EX-5・战斗 2 | 深眠域 | 洞悉三10级 | 80,683 |

## 简介

> 他将思绪化为指尖的敲击，谁说音乐不能言语？

## 技能

### 被动

**顽固**：每损失10%的生命，受到伤害降低5%

**勿忘我**：受到攻击后，若生命低于50%，则回复50%的已损失生命，进入【复仇傀儡】状态（最多触发1次）

**连续行动Ⅰ**：行动点+1

**悲怆协奏Ⅱ**：回合开始时，自身拥有【属性提升】【状态增益】则获得1层【音律】，但受到至终的仪式攻击时会驱散自身所有【属性提升】【状态增益】

**序曲**：场上没有其他友方时，每行动一次获得三层【音律】

### 咒语

**深渊乐章・1 阶**：单体攻击，造成100%精神创伤；若自身处于至少2个【属性提升】【状态增益】中，则使其陷入【石化】状态1回合

**深渊乐章・2 阶**：单体攻击，造成150%精神创伤；若自身处于至少2个【属性提升】【状态增益】中，则使其陷入【石化】状态1回合，并赋予其1层【脆弱】

**虚空乐章・1 阶**：群体攻击，对2名敌方造成135%精神创伤；自身每拥有1个【属性提升】【状态增益】，则额外造成15%精神创伤

**虚空乐章・2 阶**：群体攻击，对2名敌方造成200%精神创伤；自身每拥有1个【属性提升】【状态增益】，则额外造成25%精神创伤

### 至终的仪式

**于地狱仰望天堂**：群体攻击，对敌方全体造成240%精神本源创伤；命中时使其陷入【腐蚀】状态3回合，每回合结束时受到35%当前生命的本源创伤，最高不超过使用者最大生命的35%

## 状态

- **复仇傀儡**：创伤加成+30%，吸血率+30%，行动后失去15%当前生命（不可驱散）
- **音律**：创伤加成增加2%，可叠加
- **石化**：无法行动，受到现实创伤攻击后解除
- **脆弱**：被攻击时，受创减免-50%（生效后减少1层）
- **腐蚀**：回合结束时，受到基于持有者当前生命的本源创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Silent Pianist | 缄默钢琴师 | 緘默鋼琴師 | 沈黙のピアニスト | 침묵의 피아니스트 |
