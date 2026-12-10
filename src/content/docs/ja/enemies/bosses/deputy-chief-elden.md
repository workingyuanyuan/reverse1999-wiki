---
title: "エルデン課長"
description: "エルデン課長は深眠域と明晰域に登場するボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "エルデン課長のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Deputy Chief Elden"
  - "埃爾登警長"
  - "埃尔登警长"
  - "엘든 부국장"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekWalk_2HeartResultView.lua（明晰域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 木、岩、霊 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/)、[明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第60期 EX-5・バトル2 | 深眠域 | 木 | 洞察3 Lv.10 | 68,983 | 1 |
| 第62期 EX-5・バトル1 | 深眠域 | 岩 | 洞察3 Lv.10 | 90,983 | 2 |
| 第9期 EX-4・バトル1 | 明晰域 | 木 | 洞察3 Lv.45 | 952,698 | 1 |
| 第13期 EX-4・バトル2 | 明晰域 | 霊 | 洞察3 Lv.45 | 952,005 | 3 |
| 第16期 EX-4・バトル1 | 明晰域 | 岩 | 洞察3 Lv.45 | 952,698 | 2 |
| 第17期 EX-3・バトル1 | 明晰域 | 木 | 洞察3 Lv.20 | 502,698 | 1 |
| 第19期 EX-4・バトル2 | 明晰域 | 木 | 洞察3 Lv.45 | 952,698 | 1 |
| 第21期 EX-4・バトル1 | 明晰域 | 木 | 洞察3 Lv.45 | 952,698 | 1 |

## 紹介

> 「変装」を拒む課長。
>
> 派手な色をした衣装と、面白がって見物する部下たち。常にきっぱりと物事を決める課長も、さすがに少し戸惑いを覚えた。

## スキルセット 1

第60期 EX-5・バトル2・深眠域、第9期 EX-4・バトル1・明晰域、第17期 EX-3・バトル1・明晰域、第19期 EX-4・バトル2・明晰域、第21期 EX-4・バトル1・明晰域

### パッシブ

**治安の条令**：交差援護：味方の行動後、その味方に【強固】を1スタック付与する。

### スペル

**動員令・ランク1**：範囲バフ。味方全員が1ターンの【動員令】状態になり、味方が攻撃を受けると、味方1体にランダムなアタックスペルを1回発動させる。

**動員令・ランク2**：範囲バフ。味方全員が2ターンの【動員令】状態になり、味方が攻撃を受けると、味方1体にランダムなアタックスペルを1回発動させる。

**戦備令・ランク1**：範囲バフ。味方に【追加行動ダメージ上昇】を3スタック付与する。

**戦備令・ランク2**：範囲バフ。味方に【追加行動ダメージ上昇】を5スタック付与する。

### アルティメット

**警備スキル訓練**：自己バフ。2ターンの【課長の指示】状態になり、自身が行動するたびに、味方1体にランダムなアタックスペルを1回発動させる。

## スキルセット 2

第62期 EX-5・バトル1・深眠域、第16期 EX-4・バトル1・明晰域

### パッシブ

**治安の条令**：交差援護：味方の行動後、その味方に【強固】を1スタック付与する。

### スペル

**動員令・ランク1**：範囲バフ。味方全員が1ターンの【動員令】状態になり、味方が攻撃を受けると、味方1体にランダムなアタックスペルを1回発動させる。

**動員令・ランク2**：範囲バフ。味方全員が2ターンの【動員令】状態になり、味方が攻撃を受けると、味方1体にランダムなアタックスペルを1回発動させる。

**戦備令・ランク1**：範囲バフ。味方に【追加行動ダメージ上昇】を3スタック付与する。

**戦備令・ランク2**：範囲バフ。味方に【追加行動ダメージ上昇】を5スタック付与する。

### アルティメット

**警備スキル訓練**：自己バフ。2ターンの【課長の指示】状態になり、自身が行動するたびに、味方1体にランダムなアタックスペルを1回発動させる。

## スキルセット 3

第13期 EX-4・バトル2・明晰域

### パッシブ

**治安の条令**：交差援護：味方の行動後、その味方に【強固】を1スタック付与する。

### スペル

**動員令・ランク1**：範囲バフ。味方全員が1ターンの【動員令】状態になり、味方が攻撃を受けると、味方1体にランダムなアタックスペルを1回発動させる。

**動員令・ランク2**：範囲バフ。味方全員が2ターンの【動員令】状態になり、味方が攻撃を受けると、味方1体にランダムなアタックスペルを1回発動させる。

**戦備令・ランク1**：範囲バフ。味方に【追加行動ダメージ上昇】を3スタック付与する。

**戦備令・ランク2**：範囲バフ。味方に【追加行動ダメージ上昇】を5スタック付与する。

### アルティメット

**警備スキル訓練**：自己バフ。2ターンの【課長の指示】状態になり、自身が行動するたびに、味方1体にランダムなアタックスペルを1回発動させる。

## 状態

- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **動員令**：攻撃を受けると、エルデンは味方1体にランダムな通常スペルを1回発動させる。
- **追加行動ダメージ上昇**：追加行動時、ダメージボーナスがアップする。
- **課長の指示**：自身が行動するたびに、ランダムな味方にランダムな神秘術を発動させる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Deputy Chief Elden | 埃尔登警长 | 埃爾登警長 | エルデン課長 | 엘든 부국장 |
