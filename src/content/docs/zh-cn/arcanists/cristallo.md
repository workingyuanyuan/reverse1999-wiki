---
title: "铅玻璃"
description: "铅玻璃是 4 星岩灵感辅助角色，造成现实创伤，提高全队防御并降低敌人防御。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "笼中鸟从 2 阶起才降低现实防御；在 1 阶它只是单纯的 200% 攻击。"
lastVerified: 2026-11-22
aliases:
  - "Cristallo"
  - "鉛玻璃"
  - "クリスタッロ"
  - "크리스탈로"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:Cristallo.png"
    url: https://reverse1999.fandom.com/wiki/File:Cristallo.png
  - title: "图片档，2023-11-04 上传"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8f/Cristallo.png/revision/latest?cb=20231104161833
sources:
  - title: "re1999-data-global，国际版客户端 111.0.1077：角色与技能资料表"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "re1999-data-global，国际版客户端 111.0.1077：英文文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/configs/language/language_en.json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data，中国大陆版客户端 113.0.1422：SkillConfig.lua（各等级与洞悉的属性）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data，中国大陆版客户端 113.0.1422：HeroMo.lua（属性画面的基础数值）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom)，Cristallo，修订版 89899"
    url: https://reverse1999.fandom.com/wiki/Cristallo?oldid=89899
---

![铅玻璃全身立绘](/art/characters/cristallo.webp)

| 项目 | 内容 |
| --- | --- |
| 稀有度 | 4 星 |
| 灵感 | 岩 |
| 创伤类型 | 现实 |
| 标签 | 辅助 |
| 生日 | 12 月 30 日 |
| 共鸣调频 | [U 形组](/zh-cn/systems/resonance/)：亢奋、餍足、沉静、节制、安恬泰然 |
| 游戏内推荐的心相 | [漫长悄悄话](/zh-cn/psychubes/long-night-talk/)、[步此苦旅](/zh-cn/psychubes/take-the-hard-journey/)、[勇往直前](/zh-cn/psychubes/lets-set-sail/) |
| 中国大陆版上线 | 2023-05-31 |
| 国际版上线 | 2023-10-26 |
| 衣着 | [玻璃窗前的梦](/zh-cn/garments/events/) |
| 档案 | [封面、单品、文化、衣着与语音](/zh-cn/arcanists/cristallo/profile/) |

## 属性

| 洞悉 | 等级 | 生命 | 攻击 | 现实防御 | 精神防御 | 暴击技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,662 | 231 | 77 | 77 | 150 |
| 0 | 30 | 2,523 | 351 | 117 | 117 | 150 |
| 1 | 40 | 4,229 | 588 | 196 | 196 | 170 |
| 2 | 50 | 6,305 | 876 | 292 | 292 | 190 |

每次洞悉增加 1 级数值的 13.4%（向下取整），表中数值已计入。心相与共鸣在这些基础数值之上另外加成。

## 咒语

### 笼中鸟

**1 阶**：单体攻击，造成200%现实创伤

**2 阶**：单体攻击，造成200%现实创伤；命中时使其现实防御降低25%，持续2回合

**3 阶**：单体攻击，造成350%现实创伤；命中时使其现实防御降低35%，持续3回合

### 无尘花

**1 阶**：群体增强，赋予己方全体1层【坚固】；现实防御、精神防御提升10%，持续2回合

**2 阶**：群体增强，赋予己方全体1层【坚固】；现实防御、精神防御提升15%，持续2回合

**3 阶**：群体增强，赋予己方全体1层【坚固】；现实防御、精神防御提升20%，持续2回合

## 至终的仪式：注意放射性疗法

群体削弱，使敌方全体陷入【重伤】【放射治疗】状态2回合，回合结束时受到使用者攻击\*100%的本源创伤

## 传承

**洞悉 1・祈福页**：受到攻击后，为生命百分比最低的其他友方回复自身攻击\*40%的生命

**洞悉 2・祈福页Ⅱ**：进入战斗时，受创回复提升10%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 8,000；岩中典殘篇 ×4；破碎骨片 ×2；液化戰慄 ×2 |
| 2 | 50 | 利齒子兒 25,000；岩中典孤卷 ×8；粗糙銀錠 ×5；鹽封曼德拉 ×2 |

## 塑造

**塑造 1**：**注意放射性疗法**本源创伤提升至攻击\*110%

**塑造 2**：**笼中鸟**在咒语2/3阶时，现实防御降低的效果变为30/40%

**塑造 3**：**注意放射性疗法**本源创伤提升至攻击\*120%

**塑造 4**：**注意放射性疗法**本源创伤提升至攻击\*130%

**塑造 5**：**注意放射性疗法**本源创伤提升至攻击\*140%

## 状态

- **坚固**：被攻击时，受创减免+25%（生效后减少1层）
- **重伤**：受到的治疗效果-50%
- **放射治疗**：受创减免-15%，回合结束时受到基于释放者攻击的本源创伤

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Cristallo | 铅玻璃 | 鉛玻璃 | クリスタッロ | 크리스탈로 |
