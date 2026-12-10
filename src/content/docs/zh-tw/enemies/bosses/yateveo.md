---
title: "食人樹"
description: "食人樹是木靈感首領，造成現實與精神創傷，出現於豐收時令與回聲嶼。"
appliesTo: "重返未來：1999，國際版用戶端 111.0.1077（3.9 版）與中國大陸版用戶端 113.0.1422（4.1 版）"
caveat: "食人樹的技能依關卡而異。"
lastVerified: 2026-12-09
aliases:
  - "Yateveo"
  - "食人树"
  - "食人木"
  - "식인 나무"
sources:
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：CharacterDataConfig.lua（敵人的生命）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：TowerConfig.lua（回聲嶼）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data，中國大陸版用戶端 113.0.1422：TowerEpisodeMo.lua（回聲嶼）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global，國際版用戶端 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json與各語言的文字"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 內容 |
| --- | --- |
| 靈感 | 木 |
| 創傷類型 | 現實、精神 |
| 出現章節 | [豐收時令](/zh-tw/enemies/resource-stages/)、[回聲嶼](/zh-tw/enemies/isle-of-echoes/) |

## 關卡

| 關卡 | 模式 | 創傷類型 | 等級 | 生命 | 技能組 |
| --- | --- | --- | --- | --- | --- |
| HP-01 | 豐收時令 | 現實 | 25級 | 2,963 | 1 |
| HP-02 | 豐收時令 | 現實 | 洞悉一10級 | 4,982 | 2 |
| HP-03 | 豐收時令 | 現實 | 洞悉一25級 | 7,746 | 2 |
| HP-04 | 豐收時令 | 現實 | 洞悉二1級 | 12,026 | 3 |
| 戲劇的折射 SP-2 | 回聲嶼 | 精神 | 洞悉三50級 | 467,640 | 4 |

## 簡介

> 以人為食的古木，樹身上焦黑的黏液映現出人臉的影子。
>
> 當厲火燃盡，猙獰的面孔在餘燼中消散。一場祭奠畫上了休止符，以咒怨為代價。

## 技能組 1

HP-01・豐收時令

### 被動

**堅硬樹皮**：進入戰鬥時，受創減免+50%；每次受到傷害，受創減免-5%（最多觸發10次）

### 咒語

**突刺・1 階**：群體攻擊，對2名敵方造成150%現實創傷

**突刺・2 階**：群體攻擊，對2名敵方造成175%現實創傷；命中時使其現實防禦降低15%，持續2回合

**纏繞・1 階**：單體攻擊，造成100%現實創傷；命中時使其陷入【中毒】狀態2回合，每回合結束時，對其造成使用者攻擊\*40%的本源創傷

**纏繞・2 階**：單體攻擊，造成150%現實創傷；命中時使其陷入【中毒】狀態3回合，每回合結束時，對其造成使用者攻擊\*40%的本源創傷

### 至終的儀式

**獻祭儀典**：群體攻擊，對敵方全體造成275%現實創傷

## 技能組 2

HP-02・豐收時令、HP-03・豐收時令

### 被動

**堅硬樹皮**：進入戰鬥時，受創減免+50%；每次受到傷害，受創減免-5%（最多觸發10次）

**掙脫桎梏**：回合結束時，若自身生命低於40%，淨化自身【屬性削弱】【狀態異常】【控制】，並獲得自身最大生命25%的【免疫護盾】（最多觸發1次）

**渴血樹魂**：回合開始時，若自身【免疫護盾】未被打破，則釋放1次【獻祭儀典】；且敵方每處於1種【屬性提升】【狀態增益】，本次攻擊吸血率提升5%（最多觸發1次）

### 咒語

**突刺・1 階**：群體攻擊，對2名敵方造成150%現實創傷

**突刺・2 階**：群體攻擊，對2名敵方造成175%現實創傷；命中時使其現實防禦降低15%，持續2回合

**纏繞・1 階**：單體攻擊，造成100%現實創傷；命中時使其陷入【中毒】狀態2回合，每回合結束時，對其造成使用者攻擊\*40%的本源創傷

**纏繞・2 階**：單體攻擊，造成150%現實創傷；命中時使其陷入【中毒】狀態3回合，每回合結束時，對其造成使用者攻擊\*40%的本源創傷

### 至終的儀式

**獻祭儀典**：群體攻擊，對敵方全體造成275%現實創傷

## 技能組 3

HP-04・豐收時令

### 被動

**堅硬樹皮**：進入戰鬥時，受創減免+50%；每次受到傷害，受創減免-5%（最多觸發10次）

**掙脫桎梏**：回合結束時，若自身生命低於40%，淨化自身【屬性削弱】【狀態異常】【控制】，並獲得自身最大生命25%的【免疫護盾】（最多觸發1次）

**渴血樹魂**：回合開始時，若自身【免疫護盾】未被打破，則釋放1次【獻祭儀典】；且敵方每處於1種【屬性提升】【狀態增益】，本次攻擊吸血率提升5%（最多觸發1次）

**激昂氣勢Ⅰ**：回合開始時，攻擊、造成傷害提升1%（該效果可疊加）

### 咒語

**突刺・1 階**：群體攻擊，對2名敵方造成150%現實創傷

**突刺・2 階**：群體攻擊，對2名敵方造成175%現實創傷；命中時使其現實防禦降低15%，持續2回合

**纏繞・1 階**：單體攻擊，造成100%現實創傷；命中時使其陷入【中毒】狀態2回合，每回合結束時，對其造成使用者攻擊\*40%的本源創傷

**纏繞・2 階**：單體攻擊，造成150%現實創傷；命中時使其陷入【中毒】狀態3回合，每回合結束時，對其造成使用者攻擊\*40%的本源創傷

### 至終的儀式

**獻祭儀典**：群體攻擊，對敵方全體造成275%現實創傷

## 技能組 4

戲劇的折射 SP-2・回聲嶼

### 被動

**土地庇護**：回合開始時，獲得5層【土地庇護】。自身處於【土地庇護】時，被攻擊前使傷害來源失去10%當前生命；攻擊後使目標失去10%當前生命（若為至終的儀式，則額外失去10%當前生命）

**扎根**：行動後獲得1層【扎根】；回合開始時若處於【控制】狀態，獲得3層【扎根】

### 咒語

**模糊心態・1 階**：單體攻擊，造成200%精神創傷

**淺綠氣氛・1 階**：群體攻擊，對2名敵方造成150%精神創傷

### 至終的儀式

**虛構的接受方式**：群體攻擊，對敵方全體造成300%精神創傷

## 狀態

- **中毒**：回合結束時，受到基於釋放者攻擊的本源創傷（可以疊加）
- **控制**：眩暈，石化，噩夢，冰凍，繳械，緘默，封印等限制角色行動的效果
- **免疫護盾**：護盾存在時，不會受到【屬性削弱】【狀態異常】【控制】影響
- **獻祭儀典**：對敵方全體造成現實創傷
- **土地庇護**：受到傷害降低15%(最多疊加5層，被攻擊扣除1層)
- **扎根**：創傷加成+3%，受創回復+3%(疊加10層後變為【繁茂】)
- **繁茂**：免疫【控制】。創傷加成+30%，受創回復+30%，被攻擊使攻方受到其自身10%當前生命的本源創傷(不再獲得【扎根】)

## 名稱

| 英文 | 簡體中文 | 繁體中文 | 日文 | 韓文 |
| --- | --- | --- | --- | --- |
| Yateveo | 食人树 | 食人樹 | 食人木 | 식인 나무 |
