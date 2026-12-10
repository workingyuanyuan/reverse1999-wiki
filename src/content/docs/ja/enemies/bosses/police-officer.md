---
title: "治安警察"
description: "治安警察は明晰域に登場する獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Police Officer"
  - "치안 경찰"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekWalk_2HeartResultView.lua（明晰域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 獣 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第12期 EX-3・バトル2 | 明晰域 | 洞察3 Lv.20 | 253,367 |

## 紹介

> 秩序を維持するロンドン警察の一員。生きるため、そして家族のために仕事を頑張る。
>
> 昔かたぎで、正義感が非常に強い彼は、警棒と権力を握ったことで、さらに理想に近づいた。

## スキル

### パッシブ

**警戒態勢Ⅱ**：味方の離脱時、自身のMPが2増える。

**威嚇の律法執行**：【めまい】、【気絶】状態の敵への攻撃時、与ダメージが30%アップする。

### スペル

**警告・ランク1**：単体攻撃。200%のリアルダメージを与える。

**警告・ランク2**：単体攻撃。200%のリアルダメージを与える。命中時、対象に【めまい】を1スタック付与する。

**管制・ランク1**：単体攻撃。160%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で60%のリアルダメージを与える。

**管制・ランク2**：単体攻撃。240%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で90%のリアルダメージを与える。

### アルティメット

**武力の威嚇**：範囲攻撃。敵全員に250%のリアルダメージを与える。命中時、対象に【めまい】を1スタック付与する。

## 状態

- **めまい**：2回までスタックすると、気絶効果に変わる。気絶がすでに存在する場合はその効果の持続ターン+1。
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Police Officer | 治安警察 | 治安警察 | 治安警察 | 치안 경찰 |
