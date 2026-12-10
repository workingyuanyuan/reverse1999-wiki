---
title: "元帥の副官・モルダー"
description: "元帥の副官・モルダーは 8TH に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Moldir, Admiral's Aide"
  - "將軍副官·莫莉德爾"
  - "将军副官·莫莉德尔"
  - "장군 부관·몰디르"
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
| 8TH-21 | ストーリー | 洞察3 Lv.1 | 15,705 |
| 8TH-21 | デンジャラスモード | 洞察3 Lv.30 | 27,680 |

## 紹介

> ゼノミリタリーの軍人にして、イゴール元帥の副官と養女である。
>
> 寡黙な性格で、命令には忠実に従う。人並みではない能力を持ち、重要な仕事を多く任されている。ロペラにとっては優しいお姉さんだ。

## スキル

### パッシブ

**攻撃のテンポ**：攻撃後、【気合い】を1スタック獲得し、【再生】を1スタック失う。攻撃を受けると、【再生】を1スタック獲得し、【気合い】を1スタック失う。

### スペル

**軍用体術・ランク1**：単体攻撃。150%のリアルダメージを与える。この攻撃でクリティカルが発生すると、この攻撃をもう1回発動する。

**反撃の構え・ランク1**：自己カウンター。1ターンの【反撃の構え】状態になり、攻撃を受けると、攻撃者に反撃して150%のリアルダメージを与える。その後、対象に1ターンの【武装解除】状態を付与する。

### アルティメット

**便乗の技**：自己バフ。3ターンの間、自身のクリティカル率が100%アップする。

## 状態

- **気合い**：与ダメージが5%アップする。（最大50回までスタック可能、解除不可）
- **再生**：毎ターン開始時、自身の最大HPの1%を回復する。（最大50回までスタック可能、解除不可）
- **反撃の構え**：攻撃を受けると、攻撃者に反撃して150%のリアルダメージを与える。その後、対象に1ターンの【武装解除】状態を付与する。
- **武装解除**：アタック系スペルが使用できない。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Moldir, Admiral's Aide | 将军副官·莫莉德尔 | 將軍副官·莫莉德爾 | 元帥の副官・モルダー | 장군 부관·몰디르 |
