---
title: "在りし日の騎士"
description: "在りし日の騎士は残響の島に登場する霊本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Knight of Old"
  - "舊日騎士"
  - "旧日骑士"
  - "지난 날의 기사"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerConfig.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerEpisodeMo.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 霊 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 新時代の象徴 SP-2 | 残響の島 | 洞察3 Lv.50 | 814,320 |

## スキル

### パッシブ

**猛攻**：敵が【ステータス低下】【状態異常】【行動阻害】の時、与ダメージが50%アップする。

**打撲**：攻撃時、自身が残りHPの10%を消費し、【昔日の再現】を1スタック獲得し、追加で対象の最大HP×10%分のジェネシスダメージを与える。攻撃時、メインターゲットにシールドがある場合、この攻撃時、与ダメージが50%ダウンする。

**救援要請**：ターン開始時、自身のHPが50%未満の場合、騎士の従者を召喚する。（フィールド上に最大2体同時存在可能）

### スペル

**正義・ランク1**：単体攻撃。180%のリアルダメージを与える。この攻撃で対象を撃破すると、自身のMP+1。

**正義・ランク2**：単体攻撃。250%のリアルダメージを与える。この攻撃で対象を撃破すると、自身のMP+2。

**栄光・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

**栄光・ランク2**：範囲攻撃。敵2体に150%のリアルダメージを与え、さらに自身のMP+1。

### アルティメット

**西暦７７８年後**：範囲攻撃。敵全員に600%のリアルダメージを与える。この攻撃でいずれかの対象を撃破すると、味方全員に【激昂】を1スタック付与する。さらに追加で自身に【激昂】を1スタック付与する。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **昔日の再現**：ダメージボーナス+10%、ダメージ軽減+5%。（スタック可能）
- **激昂**：攻撃する時、ダメージボーナス+50%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Knight of Old | 旧日骑士 | 舊日騎士 | 在りし日の騎士 | 지난 날의 기사 |
