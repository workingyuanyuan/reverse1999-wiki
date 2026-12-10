---
title: "夢境のヌシ（母体）"
description: "夢境のヌシ（母体）は 4TH に登場する霊本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Lord of Dream (Matrix)"
  - "夢境之主(母體)"
  - "梦境之主(母体)"
  - "꿈속의 왕(모체)"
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
| ダメージタイプ | リアル |
| 登場する章 | [4TH 群虎黄金](/ja/enemies/4th/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 4TH-21 | ストーリー | 洞察2 Lv.20 | 20,971 |
| 4TH-21 | デンジャラスモード | 洞察2 Lv.45 | 32,773 |

## 紹介

> 人工夢遊の治療機器が作り上げたイリュージョン。
>
> 造物はその主を模倣し、体を隠した。そして目覚めることはなく、ここの意志もこれに従う。

## スキル

### パッシブ

**印の釈放**：ターン開始時、自身にかかる【悪感】が8スタックに達すると、全て消費してアルティメット【迸発する悪感】を発動する。自身にかかる【遺憾】が8スタックに達すると、全て消費してアルティメット【割れた遺憾】を発動する。

**消滅のエンディング**：ターン終了時、フィールド上に味方が存在していない場合、ダメージ半減のアルティメット【迸発する悪感】、【割れた遺憾】を発動する。

**不朽の代価**：味方がフィールド上に存在している場合、HPが0になる攻撃を受けてもふんばるが、他のパーツを破壊し、HPを最大HPの100%分回復する。（最大1回まで発動）

### アルティメット

**迸発する悪感**：単体攻撃。最もHPの高い敵1体に500%のリアルダメージを与える。命中時、対象に【悪意】を1スタック付与する。

**割れた遺憾**：範囲攻撃。敵全員に300%のリアルダメージを与える。命中時、対象に【妄念】を1スタック付与する。

## 状態

- **悪感**：8回までスタックすると、母体が強力な単体攻撃を1回発動する。
- **迸発する悪感**：強力な単体攻撃を1回発動する。
- **遺憾**：8回までスタックすると、母体が強力な範囲攻撃を1回発動する。
- **割れた遺憾**：強力な範囲攻撃を1回発動する。
- **悪意**：ダメージ軽減-5%。最大5回までスタック可。
- **妄念**：ダメージボーナス-5%。最大5回までスタック可。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Lord of Dream (Matrix) | 梦境之主(母体) | 夢境之主(母體) | 夢境のヌシ（母体） | 꿈속의 왕(모체) |
