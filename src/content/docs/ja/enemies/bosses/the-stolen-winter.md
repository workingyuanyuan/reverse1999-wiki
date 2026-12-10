---
title: "厳冬の盗作"
description: "厳冬の盗作は 12TH に登場する獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "厳冬の盗作のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "The Stolen Winter"
  - "隆冬的盜作"
  - "隆冬的盗作"
  - "혹한을 훔친 자"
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
| 本源 | 獣 |
| ダメージタイプ | リアル |
| 登場する章 | [12TH 遠征譚](/ja/enemies/12th/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 12TH-22 | ストーリー | 洞察3 Lv.60 | 84,600 | 1 |
| 12TH-22 | デンジャラスモード | 洞察3 Lv.60 | 84,600 | 2 |

## 紹介

> かつて嘲笑をもって道を塞いだ無知なる者。かつて目先の利益で檻を築いた戦争の囚人。
>
> ついに、彼は真なる答えをその手に掴み、自らの傲慢を激しく罵り、古き日の鈍さを呪い始めた。彼は凍てつく冬を盗み取り、戦慄に満ちた愉悦と、永劫に不毛の大地を、蘇生の母への供物として捧げる。

## スキルセット 1

12TH-22・ストーリー

### パッシブ

**戦況即応**：バトル開始時、【戦線】の進行度ゲージを生成する。ターン開始時、【戦線】の進行度ゲージが最大になると、バトルが敗北になる。

**戦略的布石**：ターン開始時、HPが75%、50%、25%の場合、「タチャンカ」を1体召喚する。HPが0になると、フェーズ2に入る。

### スペル

**賛歌の声・ランク1**：自己チャネル。3ターンの【絶え間なき轟音】状態になる。

### アルティメット

**焦土を轟かす支配者**：範囲攻撃。敵全員に400%のリアルダメージを与え、【戦線】の進行度ゲージが20%増加し、自身に【強固】を3スタック付与する。

## スキルセット 2

12TH-22・デンジャラスモード

### パッシブ

**戦況即応**：バトル開始時、【戦線】の進行度ゲージを生成する。ターン開始時、【戦線】の進行度ゲージが最大になると、バトルが敗北になる。

**戦略的布石**：ターン開始時、HPが75%、50%、25%の場合、「タチャンカ」を1体召喚する。HPが0になると、フェーズ2に入る。

### スペル

**賛歌の声・ランク1**：自己チャネル。3ターンの【絶え間なき轟音】状態になる。

### アルティメット

**焦土を轟かす支配者**：範囲攻撃。敵全員に400%のリアルダメージを与え、【戦線】の進行度ゲージが20%増加し、自身に【強固】を3スタック付与する。

## 状態

- **戦線**：フロートホフ部隊の進軍状況。ゲージが最大に達するとバトル敗北となる。
- **絶え間なき轟音**：範囲攻撃。敵全員に200%のリアルダメージを与える。発動するたびに威力がアップし、3回目の発動は追加で1ターンの【気絶】状態を付与する。
- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| The Stolen Winter | 隆冬的盗作 | 隆冬的盜作 | 厳冬の盗作 | 혹한을 훔친 자 |
