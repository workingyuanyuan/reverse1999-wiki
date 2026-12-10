---
title: "論客のアンジェロ"
description: "論客のアンジェロは 4TH に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Debater Angelo"
  - "辯論員安傑洛"
  - "辩论员安杰洛"
  - "변론인 안젤로"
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
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [4TH 群虎黄金](/ja/enemies/4th/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 4TH-18 | ストーリー | 洞察2 Lv.5 | 9,154 |
| 4TH-18 | デンジャラスモード | 洞察2 Lv.35 | 12,664 |

## 紹介

> 論客のアンジェロ、シカゴ駐在所の正職員。
>
> 守衛として、アンジェロは口数が多過ぎる。弁論のヘルパーとしては役に立つ存在だ。

## スキル

### パッシブ

**共栄の秩序**：離脱時、味方に【強固】を1スタック付与する。

### スペル

**麻痺器・ランク1**：単体攻撃。160%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**麻痺器・ランク2**：単体攻撃。240%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**電束銃・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

**電束銃・ランク2**：範囲攻撃。敵2体に225%のリアルダメージを与える。

### アルティメット

**速攻強心剤**：単体攻撃。450%のリアルダメージを与える。命中時、対象に1ターンの【気絶】状態を付与する。

## 状態

- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Debater Angelo | 辩论员安杰洛 | 辯論員安傑洛 | 論客のアンジェロ | 변론인 안젤로 |
