---
title: "空軍見習い・リーリャ"
description: "空軍見習い・リーリャは 3RD に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Lilya the Trainee"
  - "實習空軍·紅弩箭"
  - "实习空军·红弩箭"
  - "공군 사관생·릴리아"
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
| 本源 | 星 |
| ダメージタイプ | リアル |
| 登場する章 | [3RD 物語は何処にもあらず](/ja/enemies/3rd/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 3RD-15 | ストーリー | 洞察1 Lv.30 | 10,638 |
| 3RD-15 | デンジャラスモード | 洞察1 Lv.40 | 15,070 |

## 紹介

> ゼノミリタリー所属の空軍見習い。傲慢で身勝手なパイロット。
>
> 彼女のおかげで、瓶詰め液体の持ち込み禁止や低空での高頻度フリップの禁止など、アカデミーはより詳細な飛行マニュアルの作成に追われた。

## スキル

### パッシブ

**怒気蓄積**：ターン終了時、与ダメージが5%アップし、被ダメージが5%ダウンする。

**連続行動Ⅰ**：行動回数+1。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**テイクオフ・ランク1**：単体攻撃。160%のリアルダメージを与える。またこの攻撃でクリティカルが発生すると、貫通率が50%アップする。

**バレルロール・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

### アルティメット

**未熟な技術**：単体攻撃。450%のリアルダメージを与える。また与えたダメージ×50%分のHPを回復する。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Lilya the Trainee | 实习空军·红弩箭 | 實習空軍·紅弩箭 | 空軍見習い・リーリャ | 공군 사관생·릴리아 |
