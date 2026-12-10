---
title: "幼い守護者"
description: "幼い守護者は深眠域に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Young Protector"
  - "年幼的保護者"
  - "年幼的保护者"
  - "어린 보호자"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 星 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第25期 EX-4・バトル2 | 深眠域 | 洞察3 Lv.1 | 59,574 |
| 第26期 EX-4・バトル2 | 深眠域 | 洞察3 Lv.1 | 59,574 |

## 紹介

> 代々受け継がれる経験が、彼女にマントと斧の使い方を教える。

## スキル

### パッシブ

**ハンターの本能**：バトル開始及び3ターンごとに、【シルバーバレット】を1個獲得する。

**ハンターの本能Ⅱ**：バトル開始時、攻撃力が5%アップする。

### スペル

**一発の銀弾・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で50%のリアルダメージを与える。

**一発の銀弾・ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で75%のリアルダメージを与える。

**ブランディッシュ・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で50%のリアルダメージを与える。

**ブランディッシュ・ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で75%のリアルダメージを与える。

### アルティメット

**わるいオオカミよりも恐怖**：単体攻撃。450%のリアルダメージを与える。また与えたダメージ×50%分のHPを回復する。

## 状態

- **シルバーバレット**：攻撃後、3ターンの間、メインターゲットのリアル防御力を20%ダウンさせる。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Young Protector | 年幼的保护者 | 年幼的保護者 | 幼い守護者 | 어린 보호자 |
