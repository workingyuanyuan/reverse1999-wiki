---
title: "潮汐の女王"
description: "潮汐の女王は残響の島に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Queen of Tides"
  - "潮汐女王"
  - "조석의 여왕"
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
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 星体の悪兆 SP-2 | 残響の島 | 洞察3 Lv.50 | 574,101 |

## 紹介

> 青い血が流れる、永遠の命を持つ者。
>
> 彼女はかつて、海に潜む未知なる存在と契約を交わし、不老不死を得たと言われる。だが、その代償を知る者も、それを気にかける者もいない。

## スキル

### パッシブ

**百年の孤独**：【流血】【腐蝕】【中毒】にかからなくなる。毎ターンの開始時、自身に【エルダーブラッド】を1スタック付与する。【エルダーブラッド】：与ダメージが3%アップし、再生率が3%アップする。（解除不可。最大5回までスタック可）

**潮の満ち引き**：HPが50%を上回る場合、攻撃時、貫通率が25%アップする。HPが50%未満の場合、攻撃時、HP吸収率が25%アップする。アルティメットで攻撃する時、貫通率/HP吸収率アップの効果が倍になる。

**海の生命力**：毎回行動後、【海の生命力】を2スタック獲得する。ターン終了時、失った最大HPの15%につき、【海の生命力】を1スタック獲得する。クリティカルダメージを受けた後、【海の生命力】を1スタック消費し、自身のMP+1。

**連続行動Ⅰ**：行動回数+1。

### スペル

**ヴィガハンドバッグ・ランク1**：単体攻撃。200%のリアルダメージを与える。この攻撃時、追加で自身の攻撃力×50%分のジェネシスダメージを与える。

**アンティークシェルファン・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。この攻撃時、追加で自身の攻撃力×30%分のジェネシスダメージを与える。

### アルティメット

**エクセターの奇談**：範囲攻撃。敵全員に300%のリアルダメージを与える。またこの攻撃時のHP吸収率が30%アップする。

## 状態

- **流血**：行動終了後、発動者の攻撃力×100%のジェネシスダメージを受ける。
- **腐蝕**：ターン終了時、所有者の残りHPに基づいたジェネシスダメージを受ける。
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **エルダーブラッド**：ダメージボーナスと再生率が少しアップする。
- **海の生命力**：与えるジェネシスダメージが10%アップし、ダメージ軽減が10%アップする。\[行動阻害\]をすべて解除し、無効化する。（最大8スタック、解除不可）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Queen of Tides | 潮汐女王 | 潮汐女王 | 潮汐の女王 | 조석의 여왕 |
