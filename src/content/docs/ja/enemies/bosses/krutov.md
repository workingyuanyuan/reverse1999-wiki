---
title: "フロートホフ"
description: "フロートホフは 12TH に登場する獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Krutov"
  - "格魯托夫"
  - "格鲁托夫"
  - "크루토프"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
  - title: "Reverse: 1999 Wiki (Fandom)、Krutov (Enemy)、版 108087"
    url: https://reverse1999.fandom.com/wiki/Krutov_(Enemy)?oldid=108087
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 獣 |
| ダメージタイプ | リアル |
| 登場する章 | [12TH 遠征譚](/ja/enemies/12th/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 12TH-21 | ストーリー | 洞察3 Lv.60 | 58,725 |
| 12TH-21 | デンジャラスモード | 洞察3 Lv.60 | 58,725 |

## 紹介

> 野望に燃えるグリフィン軍の元参謀長。マヌス・ヴェンデッタと同盟を組んだ。
>
> 征服のため、略奪のため、彼は迷いもなく己の意志を貫き、あまたの命の脈を切り裂いていく。

## スキル

### パッシブ

**対空回避**：【空中支援】とランク2以上のスペルの攻撃を受けると、自身のチャネル状態をすべて解除する。3ターン目開始時、強化されたアルティメットを1回発動し、バトルを終了する。それまでに撃破されることはない。

### スペル

**野望の略奪・ランク1**：自己チャネル。3ターンの【絶え間なき轟音】状態になる。

**征服の意志・ランク1**：単体攻撃。200%のリアルダメージを与える。対象に2ターンの【裂傷Ⅰ】を付与する。

**征服の意志・ランク2**：単体攻撃。250%のリアルダメージを与える。対象に2ターンの【裂傷Ⅰ】を付与する。

### アルティメット

**塵芥の命**：範囲攻撃。敵全員に400%のリアルダメージを与え、ランダムな対象2体を2つ前の位置に移動させる。

## 状態

- **空中支援**：敵全員にその最大HPの一定割合分のジェネシスダメージを与え、対象の【チャネル】状態をすべて解除する。
- **絶え間なき轟音**：範囲攻撃。敵全員に200%のリアルダメージを与える。発動するたびに威力がアップし、3回目の発動は追加で1ターンの【気絶】状態を付与する。
- **裂傷Ⅰ**：攻撃を受けた時、追加で発動者の攻撃力×20%分のジェネシスダメージを受ける。
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Krutov | 格鲁托夫 | 格魯托夫 | フロートホフ | 크루토프 |
