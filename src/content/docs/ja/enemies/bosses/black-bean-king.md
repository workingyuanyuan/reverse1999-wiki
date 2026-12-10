---
title: "黒豆キング"
description: "黒豆キングは 7TH と深眠域に登場する知と星本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "黒豆キングのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Black Bean King"
  - "黑豆之王"
  - "검은 콩의 왕"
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
| 本源 | 知、星 |
| ダメージタイプ | メンタル |
| 登場する章 | [7TH 孤独の歌](/ja/enemies/7th/)、[深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 7TH-12 | ストーリー | 知 | 洞察2 Lv.50 | 41,707 | 1 |
| 7TH-12 | デンジャラスモード | 知 | 洞察3 Lv.30 | 62,605 | 1 |
| 第31期 EX-6・バトル2 | 深眠域 | 星 | 洞察3 Lv.20 | 120,547 | 2 |
| 第32期 EX-6・バトル2 | 深眠域 | 星 | 洞察3 Lv.20 | 120,547 | 2 |

## 紹介

> 「豆を食べてはならない」という戒律から生まれた、具現化した禁条。
>
> ここに、国王は高座に座っている。国王は愚かで、どこか見覚えのあるものでありながら、権威があり、揺るぎないものだ。ここを通り抜ける方法が一つしかない。

## スキルセット 1

7TH-12・ストーリー、7TH-12・デンジャラスモード

### パッシブ

**豆の饗宴**：バトル開始時及びターン終了時、ランダムな敵単体に1ターンの【豆嫌い】状態を付与する。味方の離脱時、最大HPの50%を失う。

**黒豆の殻**：メンタルダメージを受けると、被ダメージが30%ダウンし、攻撃者に【豆アレルギー】を1スタック付与する。

### スペル

**吹き出しの権威・ランク1**：単体攻撃。200%のメンタルダメージを与える。この攻撃時の貫通率が50%アップする。

**一粒の裁き・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。この攻撃時の貫通率が50%アップする。

### アルティメット

**歯を食いしばれ**：範囲攻撃。敵全員に300%のメンタルダメージを与える。対象が【強い豆アレルギー】状態の場合、2ターンの【気絶】を付与する。

## スキルセット 2

第31期 EX-6・バトル2・深眠域、第32期 EX-6・バトル2・深眠域

### パッシブ

**豆の饗宴**：バトル開始時及びターン終了時、ランダムな敵単体に1ターンの【豆嫌い】状態を付与する。味方の離脱時、最大HPの50%を失う。

**黒豆の殻**：メンタルダメージを受けると、被ダメージが30%ダウンし、攻撃者に【豆アレルギー】を1スタック付与する。

### スペル

**吹き出しの権威・ランク1**：単体攻撃。200%のメンタルダメージを与える。この攻撃時の貫通率が50%アップする。

**一粒の裁き・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。この攻撃時の貫通率が50%アップする。

### アルティメット

**歯を食いしばれ**：範囲攻撃。敵全員に300%のメンタルダメージを与える。対象が【強い豆アレルギー】状態の場合、2ターンの【気絶】を付与する。

## 状態

- **豆嫌い**：MPを獲得できなくなり、毎回行動後、MP-1。
- **豆アレルギー**：与ダメージが5%ダウンし、被ダメージが5%アップする。5スタックになると、【強い豆アレルギー】になる。
- **強い豆アレルギー**：与ダメージが25%ダウンし、被ダメージが25%アップする。毎回行動後、残りHP×15%分のジェネシスダメージを受ける。（解除不可、【豆アレルギー】を獲得しなくなる）
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Black Bean King | 黑豆之王 | 黑豆之王 | 黒豆キング | 검은 콩의 왕 |
