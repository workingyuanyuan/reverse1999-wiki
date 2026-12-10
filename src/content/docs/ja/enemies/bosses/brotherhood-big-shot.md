---
title: "ブラザーズの大物"
description: "ブラザーズの大物は 8TH に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Brotherhood Big Shot"
  - "兄弟會大咖"
  - "兄弟会大腕"
  - "형제단 거물"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 木 |
| ダメージタイプ | リアル |
| 登場する章 | [8TH 悲しき熱帯](/ja/enemies/8th/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 8TH-11 | ストーリー | 洞察2 Lv.50 | 19,070 |
| 8TH-11 | デンジャラスモード | 洞察3 Lv.30 | 21,469 |

## 紹介

> アポストルス・ブラザーズの用心棒。かつてはある格闘大会のスター選手だったらしい。
>
> 華麗な格闘技より、丈夫な散弾銃の方が頼りになる。引退した選手はとっくに身をもって知っているのだ。

## スキル

### パッシブ

**生存のコツ**：バトル開始時、1ターンの【器用】状態になる。

**無効な補給**：1ターン目開始時、敵のスペルデッキに【空の薬莢】を12枚入れる。

### スペル

**クラヴ・マガ・ランク1**：単体攻撃。150%のリアルダメージを与える。命中時、対象に2ターンの【灼熱の傷口】を1スタック付与する。

**クラヴ・マガ・ランク2**：単体攻撃。150%のリアルダメージを与える。命中時、対象に2ターンの【灼熱の傷口】を2スタック付与する。

**振動弾・ランク1**：範囲攻撃。敵2体に100%のリアルダメージを与える。命中時、対象に2ターンの【灼熱の傷口】を1スタック付与する。

**振動弾・ランク2**：範囲攻撃。敵2体に100%のリアルダメージを与える。命中時、対象に2ターンの【灼熱の傷口】を2スタック付与する。

### アルティメット

**終結のパフォーマンス**：単体攻撃。350%のメンタルダメージを与える。1ターンの【器用】状態になる。

## 状態

- **器用**：アルティメット以外のダメージを全て回避する。
- **空の薬莢**：何の効果もないスペル。（使用するとスペルが消えるが、行動回数-1）
- **灼熱の傷口**：被回復効果-10%。攻撃を受けた時、追加で自身の攻撃力×20%分のジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Brotherhood Big Shot | 兄弟会大腕 | 兄弟會大咖 | ブラザーズの大物 | 형제단 거물 |
