---
title: "人狼"
description: "人狼は深眠域に登場する木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "The Werewolf"
  - "狼人"
  - "늑대인간"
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
| 本源 | 木 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第58期 EX-7・バトル2 | 深眠域 | 洞察3 Lv.45 | 327,940 |

## 紹介

> 残忍で血を求める化け物。
>
> 普段は善良なハンター、真面目な鍛冶屋や親切なお隣さんである。満月の夜以外は優しく接してくれる。

## スキル

### パッシブ

**連続行動Ⅰ**：行動回数+1。

**群れの頭領**：ターン開始時、味方全員が【共生の群れ】を3スタック獲得する。味方の離脱時、MP+5。フィールド上に味方がいない場合、ダメージボーナスが50%アップする。

**オオカミの群れ**：バトル開始時、【共生の群れ】を10スタック獲得する。【共生の群れ】状態である場合、攻撃時、与ダメージが30%アップする。

### スペル

**ダーティーシング・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。自身の残りHPが50%以上の場合、追加で50%のメンタルダメージを与える。

**ダーティーシング・ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。自身の残りHPが50%以上の場合、追加で75%のメンタルダメージを与える。

**プアーガイ・ランク1**：範囲攻撃。敵2体に135%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で40%のメンタルダメージを与える。

**プアーガイ・ランク2**：範囲攻撃。敵2体に200%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で60%のメンタルダメージを与える。

### アルティメット

**俺よりうるさい奴ら**：単体攻撃。500%のメンタルダメージを与える。味方全員が発動者の攻撃力×200%分のHPを回復する。

## 状態

- **共生の群れ**：攻撃を受けた時、ダメージは味方全員で分担する。分担するたびに、1スタック減少。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| The Werewolf | 狼人 | 狼人 | 人狼 | 늑대인간 |
