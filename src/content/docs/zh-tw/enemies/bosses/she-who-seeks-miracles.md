---
title: "追尋神跡的少女"
description: "追尋神跡的少女是獸與木靈感首領，造成精神創傷，出現於深眠域。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "追尋神跡的少女的技能依關卡而異。"
lastVerified: 2026-12-09
aliases:
  - "She Who Seeks Miracles"
  - "追寻神迹的少女"
  - "神跡を追い求める少女"
  - "기적을 쫓는 소녀"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 獸、木 |
| 創傷類型 | 精神 |
| 出現章節 | [深眠域](/zh-tw/enemies/limbo/) |

## 關卡

| 關卡 | 模式 | 靈感 | 等級 | 生命 | 技能組 |
| --- | --- | --- | --- | --- | --- |
| 第 48 期 EX-7・戰鬥 2 | 深眠域 | 獸 | 洞悉三45級 | 264,638 | 1 |
| 第 60 期 EX-7・戰鬥 2 | 深眠域 | 木 | 洞悉三45級 | 304,638 | 2 |

## 簡介

> 夢境中，她依然會見到那個看著同伴化為虛無卻無能為力的弱小自己。
>
> 夢醒後，她的步伐逐漸堅定

## 技能組 1

第 48 期 EX-7・戰鬥 2・深眠域

### 被動

**追隨神跡**：進入戰鬥時，獲得10層【神跡】；回合開始時，若自身不處於【追隨神跡】狀態，則釋放至終的儀式；處於【追隨神跡】狀態時，累計受到3次至終的儀式攻擊後解除【追隨神跡】並使自身陷入【呆滯】1回合

### 咒語

**真理之外・1 階**：單體攻擊，造成100%精神創傷；本次攻擊附加目標攻擊\*50%的本源創傷。

**命運使然・1 階**：群體攻擊，對2名敵方造成100%精神創傷；本次攻擊附加目標10%當前生命的本源創傷。

### 至終的儀式

**更具象，更明亮的**：自我強化，進入【追隨神跡】狀態

## 技能組 2

第 60 期 EX-7・戰鬥 2・深眠域

### 被動

**追隨神跡**：進入戰鬥時，獲得10層【神跡】；回合開始時，若自身不處於【追隨神跡】狀態，則釋放至終的儀式；處於【追隨神跡】狀態時，累計受到3次至終的儀式攻擊後解除【追隨神跡】並使自身陷入【呆滯】1回合

### 咒語

**真理之外・1 階**：單體攻擊，造成100%精神創傷；本次攻擊附加目標攻擊\*50%的本源創傷。

**命運使然・1 階**：群體攻擊，對2名敵方造成100%精神創傷；本次攻擊附加目標10%當前生命的本源創傷。

### 至終的儀式

**更具象，更明亮的**：自我強化，進入【追隨神跡】狀態

## 狀態

- **神跡**：達到10/20/30層後，獲得\[啟程\]\[旅途\]\[權柄\](不可驅散)
- **追隨神跡**：受到傷害降低30%。回合開始時，獲得5層\[神跡\]；回合結束時，釋放咒語\[荊棘與虔誠之路\]
- **呆滯**：無法行動，無法獲得激情
- **啟程**：回合開始時驅散自身負面狀態；其他友方瀕死時，使其回復50%最大生命，之後失去3層\[神跡\]
- **旅途**：被攻擊時，每層\[神跡\]提升2%受創減免
- **權柄**：回合開始時，消耗5層\[神跡\]，驅散敵方全體正面狀態，並使其失去30%最大生命
- **荊棘與虔誠之路**：群體攻擊，對敵方全體造成100%精神創傷，本次攻擊附加目標攻擊\*25%及當前生命\*5%的本源創傷

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| She Who Seeks Miracles | 追寻神迹的少女 | 追尋神跡的少女 | 神跡を追い求める少女 | 기적을 쫓는 소녀 |
