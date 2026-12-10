---
title: "ミュオソティス"
description: "ミュオソティスは 2ND に登場する岩本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ミュオソティスのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Forget Me Not"
  - "勿忘我"
  - "포겟미낫"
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
| ダメージタイプ | メンタル |
| 登場する章 | [2ND 夜はやさし](/ja/enemies/2nd/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 2ND-13 | ストーリー | 洞察1 Lv.1 | 9,022 | 1 |
| 2ND-13 | デンジャラスモード | 洞察1 Lv.22 | 15,257 | 2 |

## 紹介

> あらゆるものの再構築を渇望する無名の人物。
>
> 2滴の毒蛇の血清、スプーン1杯の沈黙、3グラムの屈辱、指2本の永遠に後悔しない心、5オンスの忘れられない昨日。

## スキルセット 1

2ND-13・ストーリー

### パッシブ

**ミュオソティス**：攻撃を受けてHPが50%以下になると、失ったHPの50%を回復し、【復讐の人形】状態になる。（最大1回まで発動）

**連続行動Ⅰ**：行動回数+1。

### スペル

**深淵の楽章・ランク1**：単体攻撃。100%のメンタルダメージを与える。自身が2つ以上の【ステータス上昇】【状態強化】の場合、対象に1ターンの【石化】状態を付与する。

**深淵の楽章・ランク2**：単体攻撃。150%のメンタルダメージを与える。自身が2つ以上の【ステータス上昇】【状態強化】の場合、対象に1ターンの【石化】状態と1スタックの【脆弱】を付与する。

**虚空の楽章・ランク1**：範囲攻撃。敵2体に135%のメンタルダメージを与える。また自身にかかる【ステータス上昇】【状態強化】1つにつき、追加で15%のメンタルダメージを与える。

**虚空の楽章・ランク2**：範囲攻撃。敵2体に200%のメンタルダメージを与える。また自身にかかる【ステータス上昇】【状態強化】1つにつき、追加で25%のメンタルダメージを与える。

### アルティメット

**地獄から見上げる天国**：範囲攻撃。敵全員に240%のメンタルジェネシスダメージを与える。命中時、対象に3ターンの【腐蝕】状態を付与し、毎ターンの終了時に残りHP×35%分（発動者の最大HP×35%を超えない）のジェネシスダメージを与える。

## スキルセット 2

2ND-13・デンジャラスモード

### パッシブ

**意固地**：HPが10%減少するごとに、被ダメージが5%ダウンする。

**ミュオソティス**：攻撃を受けてHPが50%以下になると、失ったHPの50%を回復し、【復讐の人形】状態になる。（最大2回まで発動）

**連続行動Ⅰ**：行動回数+1。

### スペル

**深淵の楽章・ランク1**：単体攻撃。100%のメンタルダメージを与える。自身が2つ以上の【ステータス上昇】【状態強化】の場合、対象に1ターンの【石化】状態を付与する。

**深淵の楽章・ランク2**：単体攻撃。150%のメンタルダメージを与える。自身が2つ以上の【ステータス上昇】【状態強化】の場合、対象に1ターンの【石化】状態と1スタックの【脆弱】を付与する。

**虚空の楽章・ランク1**：範囲攻撃。敵2体に135%のメンタルダメージを与える。また自身にかかる【ステータス上昇】【状態強化】1つにつき、追加で15%のメンタルダメージを与える。

**虚空の楽章・ランク2**：範囲攻撃。敵2体に200%のメンタルダメージを与える。また自身にかかる【ステータス上昇】【状態強化】1つにつき、追加で25%のメンタルダメージを与える。

### アルティメット

**地獄から見上げる天国**：範囲攻撃。敵全員に240%のメンタルジェネシスダメージを与える。命中時、対象に3ターンの【腐蝕】状態を付与し、毎ターンの終了時に残りHP×35%分（発動者の最大HP×35%を超えない）のジェネシスダメージを与える。

## 状態

- **復讐の人形**：ダメージボーナス+30%、HP吸収率+30%。行動終了後に残りHPの15%を失う。（解除不可）
- **石化**：行動不能。リアルダメージを受けると解除される。
- **脆弱**：攻撃を受けた時、ダメージ軽減-50%。（発動すると1スタック減少）
- **腐蝕**：ターン終了時、所有者の残りHPに基づいたジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Forget Me Not | 勿忘我 | 勿忘我 | ミュオソティス | 포겟미낫 |
