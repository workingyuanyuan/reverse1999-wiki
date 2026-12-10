---
title: "ファントムエチケット"
description: "ファントムエチケットは 4TH に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ファントムエチケットのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Phantom Etiquette"
  - "濁導從者"
  - "浊导从者"
  - "사악한 전도사"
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
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| 登場する章 | [4TH 群虎黄金](/ja/enemies/4th/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 4TH-13 | ストーリー | 洞察2 Lv.5 | 11,931 | 1 |
| 4TH-13 | デンジャラスモード | 洞察2 Lv.35 | 16,885 | 2 |

## 紹介

> ヴェンデッタ門徒のイリュージョン。導きの者の分身、またはその欠片。
>
> 彼女のために生き、彼女のために死ぬ、最も忠実な人形。

## スキルセット 1

4TH-13・ストーリー

### パッシブ

**過去への執着**：自身のHPが50%以下の時、攻撃を受けると、敵の全てのMPを吸収する。（最大1回まで発動）

**アルティメット余波Ⅰ**：アルティメットの発動後、自身に【激昂】を1スタック付与する。

**連続行動Ⅰ**：行動回数+1。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**烏有に帰す・ランク1**：範囲攻撃。敵2体に135%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で40%のメンタルダメージを与える。

**ブルーミングイリュージョン・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**理不尽な創造物**：範囲攻撃。敵全員に275%のメンタルダメージを与える。また与えたダメージ×40%分のHPを回復する。

## スキルセット 2

4TH-13・デンジャラスモード

### パッシブ

**過去への執着**：自身のHPが50%以下の時、攻撃を受けると、敵の全てのMPを吸収する。（最大1回まで発動）

**アルティメット余波Ⅰ**：アルティメットの発動後、自身に【激昂】を1スタック付与する。

**連続行動Ⅱ**：行動回数+2。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**烏有に帰す・ランク1**：範囲攻撃。敵2体に135%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で40%のメンタルダメージを与える。

**ブルーミングイリュージョン・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**理不尽な創造物**：範囲攻撃。敵全員に275%のメンタルダメージを与える。また与えたダメージ×40%分のHPを回復する。

## 状態

- **激昂**：攻撃する時、ダメージボーナス+50%。（発動すると1スタック減少）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Phantom Etiquette | 浊导从者 | 濁導從者 | ファントムエチケット | 사악한 전도사 |
