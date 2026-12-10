---
title: "スライムトライアングルリスト"
description: "スライムトライアングルリストは 2ND と明晰域に登場するボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "スライムトライアングルリストのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Slime Trianglist"
  - "黑膿敲擊手"
  - "黑脓敲击手"
  - "슬라임 퍼커셔니스트"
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
| 本源 | 霊、知、岩、木 |
| ダメージタイプ | メンタル |
| 登場する章 | [2ND 夜はやさし](/ja/enemies/2nd/)、[明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 2ND-08 | ストーリー | 霊 | Lv.25 | 5,011 | 1 |
| 2ND-08 | デンジャラスモード | 霊 | 洞察1 Lv.10 | 8,739 | 2 |
| 第5期 EX-4・バトル1 | 明晰域 | 知 | 洞察3 Lv.45 | 249,508 | 3 |
| 第6期 EX-4・バトル1 | 明晰域 | 知 | 洞察3 Lv.45 | 233,914 | 3 |
| 第17期 EX-4・バトル2 | 明晰域 | 岩 | 洞察3 Lv.45 | 303,914 | 4 |
| 第18期 EX-3・バトル1 | 明晰域 | 岩 | 洞察3 Lv.20 | 153,914 | 4 |
| 第22期 EX-4・バトル1 | 明晰域 | 木 | 洞察3 Lv.45 | 309,508 | — |

## 紹介

> マヌス・ヴェンデッタの忠実な信者。
>
> ストームが到来した時、マヌス・ヴェンデッタの信者も自分がすでに自分ではない事実に直面することになる。

## スキルセット 1

2ND-08・ストーリー

### パッシブ

**溶解と再生**：ターン終了時、HPが50%以上の場合、残りHPの20%を失う。HPが50%以下の場合、失ったHPの10%を回復する。

**アルティメット余波Ⅱ**：アルティメットの発動後、自身に【強固】を2スタック付与する。

**連続行動Ⅰ**：行動回数+1。

### スペル

**エセリアルエコー・ランク1**：単体攻撃。150%のメンタルダメージを与える。命中時、1ターンの間、対象の被ダメージを20%アップさせる。

**アキュートロール・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**愚者のソナタ**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## スキルセット 2

2ND-08・デンジャラスモード

### パッシブ

**溶解と再生**：ターン終了時、HPが50%以上の場合、残りHPの20%を失う。HPが50%以下の場合、失ったHPの10%を回復する。

**アルティメット余波Ⅱ**：アルティメットの発動後、自身に【強固】を2スタック付与する。

**連続行動Ⅱ**：行動回数+2。

### スペル

**エセリアルエコー・ランク1**：単体攻撃。150%のメンタルダメージを与える。命中時、1ターンの間、対象の被ダメージを20%アップさせる。

**アキュートロール・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**愚者のソナタ**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## スキルセット 3

第5期 EX-4・バトル1・明晰域、第6期 EX-4・バトル1・明晰域

### パッシブ

**溶解と再生**：ターン終了時、HPが50%以上の場合、残りHPの20%を失う。HPが50%以下の場合、失ったHPの10%を回復する。

**アルティメット余波Ⅱ**：アルティメットの発動後、自身に【強固】を2スタック付与する。

### スペル

**エセリアルエコー・ランク1**：単体攻撃。150%のメンタルダメージを与える。命中時、1ターンの間、対象の被ダメージを20%アップさせる。

**アキュートロール・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**愚者のソナタ**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## スキルセット 4

第17期 EX-4・バトル2・明晰域、第18期 EX-3・バトル1・明晰域

### パッシブ

**溶解と再生**：ターン終了時、HPが50%以上の場合、残りHPの20%を失う。HPが50%以下の場合、失ったHPの10%を回復する。

**アルティメット余波Ⅱ**：アルティメットの発動後、自身に【強固】を2スタック付与する。

### スペル

**エセリアルエコー・ランク1**：単体攻撃。150%のメンタルダメージを与える。命中時、1ターンの間、対象の被ダメージを20%アップさせる。

**アキュートロール・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**愚者のソナタ**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## 状態

- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Slime Trianglist | 黑脓敲击手 | 黑膿敲擊手 | スライムトライアングルリスト | 슬라임 퍼커셔니스트 |
