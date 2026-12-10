---
title: "奇妙なゴミ袋"
description: "奇妙なゴミ袋は 3RD と明晰域に登場する星と岩本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "奇妙なゴミ袋のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "A Weird Garbage Bag"
  - "奇異的錫箔垃圾袋"
  - "奇异的锡箔垃圾袋"
  - "기이한 쓰레기봉투"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekWalk_2HeartResultView.lua（明晰域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 星、岩 |
| ダメージタイプ | メンタル |
| 登場する章 | [3RD 物語は何処にもあらず](/ja/enemies/3rd/)、[明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 3RD-03 | ストーリー | 星 | 洞察1 Lv.10 | 12,203 | 1 |
| 3RD-03 | デンジャラスモード | 星 | 洞察1 Lv.30 | 16,709 | 1 |
| 第6期 EX-4・バトル1 | 明晰域 | 岩 | 洞察3 Lv.45 | 711,172 | 2 |
| 第17期 EX-4・バトル2 | 明晰域 | 岩 | 洞察3 Lv.45 | 901,172 | 3 |
| 第18期 EX-3・バトル1 | 明晰域 | 岩 | 洞察3 Lv.20 | 501,172 | 3 |

## 紹介

> リハビリセンターに設置されている耐熱性に優れたアルミ製のゴミ袋。
>
> 自我を持つゴミ袋はそれほど珍しくないのかもしれない。それよりもどうやって自分の口を結んでいるのかの方が興味深い。

## スキルセット 1

3RD-03・ストーリー、3RD-03・デンジャラスモード

### パッシブ

**袋入りの負けん気**：【沈黙】状態の敵への攻撃時、与ダメージが20%アップする。

**連続行動Ⅰ**：行動回数+1。

### スペル

**動くな！・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**近づくな！・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### アルティメット

**偉大なる――！**：単体攻撃。450%のメンタルダメージを与える。命中時、対象に2ターンの【沈黙】状態を付与する。

## スキルセット 2

第6期 EX-4・バトル1・明晰域

### パッシブ

**袋入りの負けん気**：【沈黙】状態の敵への攻撃時、与ダメージが20%アップする。

**連続行動Ⅰ**：行動回数+1。

**警告する夢**：ターン開始時、覚醒フィールド中の場合、2ターンの間、味方キャラのリアル防御力+25%、メンタル防御力+25%。

### スペル

**動くな！・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**近づくな！・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### アルティメット

**偉大なる――！**：単体攻撃。450%のメンタルダメージを与える。命中時、対象に2ターンの【沈黙】状態を付与する。

## スキルセット 3

第17期 EX-4・バトル2・明晰域、第18期 EX-3・バトル1・明晰域

### パッシブ

**袋入りの負けん気**：【沈黙】状態の敵への攻撃時、与ダメージが20%アップする。

### スペル

**動くな！・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**近づくな！・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### アルティメット

**偉大なる――！**：単体攻撃。450%のメンタルダメージを与える。命中時、対象に2ターンの【沈黙】状態を付与する。

## 状態

- **沈黙**：バフ・デバフ・ヒール・カウンター系スペルが使用できない。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| A Weird Garbage Bag | 奇异的锡箔垃圾袋 | 奇異的錫箔垃圾袋 | 奇妙なゴミ袋 | 기이한 쓰레기봉투 |
