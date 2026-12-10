---
title: "ハインリヒ"
description: "ハインリヒは 6TH と深眠域に登場する霊と木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ハインリヒのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Heinrich"
  - "海因里希"
  - "하인리히"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 霊、木 |
| ダメージタイプ | メンタル |
| 登場する章 | [6TH 星は光りぬ](/ja/enemies/6th/)、[深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 6TH-21 | ストーリー | 霊 | 洞察2 Lv.45 | 30,296 | 1 |
| 6TH-21 | デンジャラスモード | 霊 | 洞察3 Lv.30 | 39,991 | 1 |
| 第27期 EX-5・バトル2 | 深眠域 | 木 | 洞察3 Lv.10 | 56,943 | 2 |
| 第28期 EX-5・バトル2 | 深眠域 | 木 | 洞察3 Lv.10 | 56,943 | 2 |
| 第59期 EX-6・バトル1 | 深眠域 | 木 | 洞察3 Lv.20 | 126,943 | 2 |

## 紹介

> 一度「ストーム」を越えて戻ってきた人。
>
> 夢は粉々に砕け散り、雨の幕が地面から立ち上がり、2つ目の同じ川が天に昇っていく。

## スキルセット 1

6TH-21・ストーリー、6TH-21・デンジャラスモード

### パッシブ

**セットデザイナー**：バトル開始時及び3ターンごとに、陣法【カーテンの中】を配置する。

**超然**：自然本源の対象からの攻撃を受けた時、被ダメージが30%ダウンする。

### スペル

**古い夢のために・ランク1**：単体攻撃。150%のメンタルダメージを与える。味方に【術式の源】を1スタック付与する。

**古い夢のために・ランク2**：単体攻撃。225%のメンタルダメージを与える。味方に【術式の源】を1スタック付与する。

**明日のために・ランク1**：範囲バフ。味方全員に【強固】を1スタック付与し、追加で味方に【術式の源】を2スタック付与する。

**明日のために・ランク2**：範囲バフ。味方全員に【強固】を2スタック付与し、追加で味方に【術式の源】を3スタック付与する。

### アルティメット

**分離の宣言**：範囲攻撃。敵全員に300%のメンタルダメージを与える。命中時、対象のMP-1、1ターンの【動揺】状態を付与する。

## スキルセット 2

第27期 EX-5・バトル2・深眠域、第28期 EX-5・バトル2・深眠域、第59期 EX-6・バトル1・深眠域

### パッシブ

**セットデザイナー**：バトル開始時及び3ターンごとに、陣法【カーテンの中】を配置する。

### スペル

**古い夢のために・ランク1**：単体攻撃。150%のメンタルダメージを与える。味方に【術式の源】を1スタック付与する。

**古い夢のために・ランク2**：単体攻撃。225%のメンタルダメージを与える。味方に【術式の源】を1スタック付与する。

**明日のために・ランク1**：範囲バフ。味方全員に【強固】を1スタック付与し、追加で味方に【術式の源】を2スタック付与する。

**明日のために・ランク2**：範囲バフ。味方全員に【強固】を2スタック付与し、追加で味方に【術式の源】を3スタック付与する。

### アルティメット

**分離の宣言**：範囲攻撃。敵全員に300%のメンタルダメージを与える。命中時、対象のMP-1、1ターンの【動揺】状態を付与する。

## 状態

- **カーテンの中**：味方全員の貫通率が20%アップする。攻撃後、対象に【朦朧】を1スタック付与する。
- **術式の源**：攻撃を行うために必要なエネルギー。
- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **動揺**：MPが得られない。
- **朦朧**：クリティカル耐性率-25%。（スタック可。各スタックの持続時間は単独で計算される）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Heinrich | 海因里希 | 海因里希 | ハインリヒ | 하인리히 |
