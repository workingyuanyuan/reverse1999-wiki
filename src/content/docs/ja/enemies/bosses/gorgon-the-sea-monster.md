---
title: "ゴルゴン"
description: "ゴルゴンは 5TH に登場する知本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ゴルゴンのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Gorgon the Sea Monster"
  - "海怪戈爾貢"
  - "海怪戈尔贡"
  - "바다 괴물 고르곤"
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
| 本源 | 知 |
| ダメージタイプ | リアル |
| 登場する章 | [5TH 洞窟の囚人](/ja/enemies/5th/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 5TH-05 | ストーリー | 洞察2 Lv.20 | 14,557 | 1 |
| 5TH-05 | デンジャラスモード | 洞察3 Lv.1 | 31,050 | 2 |

## 紹介

> 海に生息する伝説の巨大怪獣。
>
> キャプテンたちをゾッとさせる海の悪夢、海難事故と海流の災厄を具現化したもの、最も恐ろしいベッドタイムストーリー。

## スキルセット 1

5TH-05・ストーリー

### パッシブ

**回復期**：瀕死状態になると、他の触手が直ちに離脱し、自身が最大HP×50%分のHPを回復し、2ターンの【深海の畏怖】状態になる。さらにコアが露出する。

**海流の加護**：被ダメージが40%ダウンし、被ジェネシスダメージが100%アップする。

**連続行動Ⅰ**：行動回数+1。

**再生期**：触手離脱時、活気を集め、一定ターン経過後に再度召喚する。自身が瀕死状態になると、すでに活気が集められた場合、召喚間隔のターン数+2

**阻害無効**：【行動阻害】の影響を受けない。

### スペル

**プレート震動・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

**プレート震動・ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

**海流の轟き・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

**海流の轟き・ランク2**：範囲攻撃。敵2体に225%のリアルダメージを与える。

### アルティメット

**最古のトリビュート**：範囲攻撃。敵全員に300%のリアルダメージを与え、対象に【虚弱】を1スタック付与する。

## スキルセット 2

5TH-05・デンジャラスモード

### パッシブ

**回復期**：瀕死状態になると、他の触手が直ちに離脱し、自身が最大HP×50%分のHPを回復し、2ターンの【深海の畏怖】状態になる。さらにコアが露出する。

**海流の加護**：被ダメージが40%ダウンし、被ジェネシスダメージが100%アップする。

**連続行動Ⅰ**：行動回数+1。

**再生期**：触手離脱時、活気を集め、一定ターン経過後に再度召喚する。自身が瀕死状態になると、すでに活気が集められた場合、召喚間隔のターン数+2

**阻害無効**：【行動阻害】の影響を受けない。

### スペル

**プレート震動・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

**プレート震動・ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

**海流の轟き・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

**海流の轟き・ランク2**：範囲攻撃。敵2体に225%のリアルダメージを与える。

### アルティメット

**最古のトリビュート**：範囲攻撃。敵全員に300%のリアルダメージを与え、対象に【虚弱】を1スタック付与する。

## 状態

- **深海の畏怖**：行動不能、行動回数-1、ダメージを受けなくなる。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **虚弱**：攻撃する時、ダメージボーナス-25%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Gorgon the Sea Monster | 海怪戈尔贡 | 海怪戈爾貢 | ゴルゴン | 바다 괴물 고르곤 |
