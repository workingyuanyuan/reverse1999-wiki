---
title: "チャドクガ"
description: "チャドクガは明晰域に登場する獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Oak Processionary Moth"
  - "櫟列隊蛾"
  - "栎列队蛾"
  - "참나무 털나방"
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
| 第4期 EX-2・バトル2 | 明晰域 | 洞察3 Lv.1 | 79,793 |

## 紹介

> もこもこの毛が生えた蛾。植物、清掃員、医者にとっては悪夢のような存在。
>
> 教材にはこれに遭遇した際の緊急処置法が詳しく書かれていない。だが心配無用。看護師さんたちは非常に手慣れている。

## スキル

### パッシブ

**吸血欲望**：自身にかかる【ステータス低下】【状態異常】【行動阻害】1つにつき、HP吸収率が20%アップする。

### スペル

**綿毛の刺激・ランク1**：単体攻撃。160%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で60%のリアルダメージを与える。

**綿毛の刺激・ランク2**：単体攻撃。240%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で90%のリアルダメージを与える。

**吸血の襲撃・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

**吸血の襲撃・ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

### アルティメット

**腐敗の源**：範囲攻撃。敵全員に250%のリアルダメージを与える。命中時、対象に【めまい】を1スタック付与する。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **めまい**：2回までスタックすると、気絶効果に変わる。気絶がすでに存在する場合はその効果の持続ターン+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Oak Processionary Moth | 栎列队蛾 | 櫟列隊蛾 | チャドクガ | 참나무 털나방 |
