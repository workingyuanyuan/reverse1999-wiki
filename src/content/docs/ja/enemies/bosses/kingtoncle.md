---
title: "ロード・紙箱カーバンクル"
description: "ロード・紙箱カーバンクルは埃の軌道に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Kingtoncle"
  - "紙箱之主"
  - "纸箱之主"
  - "종이상자의 왕"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| 登場する章 | [埃の軌道](/ja/enemies/resource-stages/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| LP-05 | 埃の軌道 | 洞察1 Lv.40 | 7,724 |
| LP-06 | 埃の軌道 | 洞察2 Lv.10 | 9,370 |

## 紹介

> ダストを呑み込む魔精の領主。
>
> その箱の中に入らないぐらい大きくなった。しかし依然として何かに包まれる感覚が好きでたまらない。

## スキル

### パッシブ

**鋭い嗅覚**：HPが30%以下の敵を攻撃する時、与ダメージが15%アップする。

### スペル

**プレイマインドセット・ランク1**：単体攻撃。150%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×40%分回復する。

**プレイマインドセット・ランク2**：単体攻撃。225%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×60%分回復する。

**ゴールデンムード・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**ゴールデンムード・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与える。命中時、対象のMP-1。

### アルティメット

**所有物と表現方法**：範囲攻撃。敵全員に300%のメンタルダメージを与える。攻撃後、対象に【虚弱】を1スタック付与する。

## 状態

- **虚弱**：攻撃する時、ダメージボーナス-25%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Kingtoncle | 纸箱之主 | 紙箱之主 | ロード・紙箱カーバンクル | 종이상자의 왕 |
