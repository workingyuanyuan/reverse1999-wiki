---
title: "巨ウサギ・ジャック"
description: "巨ウサギ・ジャックは 1ST と明晰域に登場する獣と星本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "巨ウサギ・ジャックのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Jackalope"
  - "傑克巨兔"
  - "杰克巨兔"
  - "잭 래빗"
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
| 本源 | 獣、星 |
| ダメージタイプ | メンタル |
| 登場する章 | [1ST われらの時代](/ja/enemies/1st/)、[明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 1ST-04 | ストーリー | Lv.1 | 1,197 | 1 |
| 1ST-04 | デンジャラスモード | Lv.20 | 1,923 | 2 |
| 第1期 EX-1・バトル1 | 明晰域 | 洞察2 Lv.35 | 49,664 | 3 |
| 第8期 EX-2・バトル1 | 明晰域 | 洞察3 Lv.1 | 78,248 | 4 |
| 第10期 EX-2・バトル2 | 明晰域 | 洞察3 Lv.1 | 79,366 | 3 |
| 第12期 EX-1・バトル1 | 明晰域 | 洞察2 Lv.35 | 54,631 | 3 |

## 紹介

> 巨大な角を持ったウサギ型の魔精。
>
> 最初に目撃されたのは1829年のハロウィンにまで遡る。80年代で最もクレイジーなハロウィンだったので、みんなの記憶に残っている。

## スキルセット 1

1ST-04・ストーリー

### スペル

**メルトマインド・ランク1**：単体攻撃。100%のメンタルダメージを与える。命中時、対象に2ターンの【腐蝕】状態を付与し、毎ターン終了時に残りHP×15%分（発動者の最大HP×15%を超えない）のジェネシスダメージを与える。

**メルトマインド・ランク2**：単体攻撃。150%のメンタルダメージを与える。命中時、対象に3ターンの【腐蝕】状態を付与し、毎ターン終了時に残りHP×20%分（発動者の最大HP×20%を超えない）のジェネシスダメージを与える。

**ソウルスパイ・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**ソウルスパイ・ランク2**：範囲攻撃。敵2体に225%のメンタルダメージを与える。

### アルティメット

**ハッピーハロウィン**：範囲攻撃。敵全員に260%のメンタルダメージを与える。自身のHPが50%以上の場合、追加で130%のメンタルダメージを与える。

## スキルセット 2

1ST-04・デンジャラスモード

### パッシブ

**跳ねジャック**：受けるダメージが自身のHPの30%を超えない。

### スペル

**メルトマインド・ランク1**：単体攻撃。100%のメンタルダメージを与える。命中時、対象に2ターンの【腐蝕】状態を付与し、毎ターン終了時に残りHP×15%分（発動者の最大HP×15%を超えない）のジェネシスダメージを与える。

**メルトマインド・ランク2**：単体攻撃。150%のメンタルダメージを与える。命中時、対象に3ターンの【腐蝕】状態を付与し、毎ターン終了時に残りHP×20%分（発動者の最大HP×20%を超えない）のジェネシスダメージを与える。

**ソウルスパイ・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**ソウルスパイ・ランク2**：範囲攻撃。敵2体に225%のメンタルダメージを与える。

### アルティメット

**ハッピーハロウィン**：範囲攻撃。敵全員に260%のメンタルダメージを与える。自身のHPが50%以上の場合、追加で130%のメンタルダメージを与える。

## スキルセット 3

第1期 EX-1・バトル1・明晰域、第10期 EX-2・バトル2・明晰域、第12期 EX-1・バトル1・明晰域

### パッシブ

**跳ねジャック**：受けるダメージが自身のHPの30%を超えない。

**意固地**：HPが10%減少するごとに、被ダメージが5%ダウンする。

### スペル

**メルトマインド・ランク1**：単体攻撃。100%のメンタルダメージを与える。命中時、対象に2ターンの【腐蝕】状態を付与し、毎ターン終了時に残りHP×15%分（発動者の最大HP×15%を超えない）のジェネシスダメージを与える。

**メルトマインド・ランク2**：単体攻撃。150%のメンタルダメージを与える。命中時、対象に3ターンの【腐蝕】状態を付与し、毎ターン終了時に残りHP×20%分（発動者の最大HP×20%を超えない）のジェネシスダメージを与える。

**ソウルスパイ・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**ソウルスパイ・ランク2**：範囲攻撃。敵2体に225%のメンタルダメージを与える。

### アルティメット

**ハッピーハロウィン**：範囲攻撃。敵全員に260%のメンタルダメージを与える。自身のHPが50%以上の場合、追加で130%のメンタルダメージを与える。

## スキルセット 4

第8期 EX-2・バトル1・明晰域

### パッシブ

**跳ねジャック**：受けるダメージが自身のHPの30%を超えない。

**意固地**：HPが10%減少するごとに、被ダメージが5%ダウンする。

### スペル

**メルトマインド・ランク1**：単体攻撃。100%のメンタルダメージを与える。命中時、対象に2ターンの【腐蝕】状態を付与し、毎ターン終了時に残りHP×15%分（発動者の最大HP×15%を超えない）のジェネシスダメージを与える。

**メルトマインド・ランク2**：単体攻撃。150%のメンタルダメージを与える。命中時、対象に3ターンの【腐蝕】状態を付与し、毎ターン終了時に残りHP×20%分（発動者の最大HP×20%を超えない）のジェネシスダメージを与える。

**ソウルスパイ・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**ソウルスパイ・ランク2**：範囲攻撃。敵2体に225%のメンタルダメージを与える。

### アルティメット

**ハッピーハロウィン**：範囲攻撃。敵全員に260%のメンタルダメージを与える。自身のHPが50%以上の場合、追加で130%のメンタルダメージを与える。

## 状態

- **腐蝕**：ターン終了時、所有者の残りHPに基づいたジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Jackalope | 杰克巨兔 | 傑克巨兔 | 巨ウサギ・ジャック | 잭 래빗 |
