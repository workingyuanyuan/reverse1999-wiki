---
title: "帕米埃"
description: "帕米埃是 5 星兽灵感神秘学家，造成附加本源创伤的精神创伤，并治疗全队。"
appliesTo: "重返未来：1999，国际版客户端 111.0.1077（3.9 版）与中国大陆版客户端 113.0.1422（4.1 版）"
caveat: "强权从 2 阶起才附加本源创伤；在 1 阶它只是单纯的 200% 精神创伤攻击。"
lastVerified: 2026-11-22
aliases:
  - "Dikke"
  - "パミエ"
  - "디케"
art:
  - title: "Reverse: 1999 Wiki (Fandom)，File:Dikke.png"
    url: https://reverse1999.fandom.com/wiki/File:Dikke.png
  - title: "图片档，2023-11-03 上传"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b9/Dikke.png/revision/latest?cb=20231103040402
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
  - title: "Reverse: 1999 Wiki (Fandom)，Dikke，修订版 84980"
    url: https://reverse1999.fandom.com/wiki/Dikke?oldid=84980
---

![帕米埃全身立绘](/art/characters/dikke.webp)

| 项目 | 内容 |
| --- | --- |
| 稀有度 | 5 星 |
| 灵感 | 兽 |
| 创伤类型 | 精神 |
| 标签 | 治疗 |
| 生日 | 10 月 10 日 |
| 共鸣调频 | [Z 形组](/zh-cn/systems/resonance/)：洞彻、赤诚、怜悯、安恬泰然、循序平衡 |
| 游戏内推荐的心相 | [步此苦旅](/zh-cn/psychubes/take-the-hard-journey/) |
| 中国大陆版上线 | 2023-05-31 |
| 国际版上线 | 2023-10-26 |
| 衣着 | [枪尖向上](/zh-cn/garments/pass/) |
| 档案 | [封面、单品、文化、衣着与语音](/zh-cn/arcanists/dikke/profile/) |

## 属性

| 洞悉 | 等级 | 生命 | 攻击 | 现实防御 | 精神防御 | 暴击技巧 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 235 | 106 | 124 | 216 |
| 0 | 30 | 2,097 | 356 | 161 | 188 | 216 |
| 1 | 40 | 3,515 | 596 | 269 | 315 | 244 |
| 2 | 50 | 5,242 | 889 | 401 | 470 | 272 |
| 3 | 60 | 6,167 | 1,046 | 472 | 553 | 300 |

每次洞悉增加 1 级数值的 13.4%（向下取整），表中数值已计入。心相与共鸣在这些基础数值之上另外加成。

## 咒语

### 强权

**1 阶**：单体攻击，造成200%精神创伤

**2 阶**：单体攻击，造成200%精神创伤；额外附加自身攻击\*50%的本源创伤

**3 阶**：单体攻击，造成300%精神创伤；额外附加自身攻击\*100%的本源创伤

### 正义

**1 阶**：群体治疗，使己方全体回复使用者攻击\*60%生命；若目标生命低于50%，则额外回复使用者攻击\*30%的生命

**2 阶**：群体治疗，使己方全体回复使用者攻击\*90%生命；若目标生命低于50%，则额外回复使用者攻击\*45%的生命

**3 阶**：群体治疗，使己方全体回复使用者攻击\*150%生命；若目标生命低于50%，则额外回复使用者攻击\*75%的生命

## 至终的仪式：出格的审判官

单体攻击，驱散自身所有【属性削弱】【状态异常】【控制】，并进入【免疫】1回合；对目标造成400%精神创伤，额外造成攻击\*100%的本源创伤

## 传承

**洞悉 1・公允**：攻击时，若自身生命百分比高于目标，则攻击提升15%

**洞悉 2・公允Ⅱ**：进入战斗时，攻击提升5%

**洞悉 3・公允Ⅲ**：攻击时，若自身生命百分比低于目标，则吸血率提升15%

| 洞悉 | 等級上限 | 材料 |
| --- | --- | --- |
| 1 | 40 | 利齒子兒 12,000；獸涎典殘篇 ×6；苦鹽簇 ×4；粗糙銀錠 ×4 |
| 2 | 50 | 利齒子兒 30,000；獸涎典孤卷 ×8；未知種根骨 ×4；百靈百驗鳥 ×3 |
| 3 | 60 | 利齒子兒 120,000；獸涎典全章 ×12；鉑金通靈板 ×4；金羊毛 ×2 |

## 塑造

**塑造 1**：**出格的审判官**造成的本源创伤提升至使用者攻击\*130%

**塑造 2**：**强权**在咒语1/2/3阶时，造成的精神创伤提升至220/230/350%

**塑造 3**：**出格的审判官**造成的本源创伤提升至使用者攻击\*170%

**塑造 4**：**正义**在咒语1/2/3阶时.回复量提升至使用者攻击\*70/105/175%的生命

**塑造 5**：**出格的审判官**造成的本源创伤提升至使用者攻击\*210%

## 状态

- **控制**：眩晕，石化，噩梦，冰冻，缴械，缄默，封印等限制角色行动的效果
- **免疫**：不会受到【属性削弱】【状态异常】【控制】影响

## 名称

| 英文 | 简体中文 | 繁体中文 | 日文 | 韩文 |
| --- | --- | --- | --- | --- |
| Dikke | 帕米埃 | 帕米埃 | パミエ | 디케 |
