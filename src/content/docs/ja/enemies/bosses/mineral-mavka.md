---
title: "岩・マフカ"
description: "岩・マフカは山脈の声に登場する岩本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "岩・マフカのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Mineral · Mavka"
  - "岩·露薩爾姬"
  - "岩·露萨尔姬"
  - "암석·루살키"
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
| 本源 | 岩 |
| ダメージタイプ | メンタル |
| 登場する章 | [山脈の声](/ja/enemies/resource-stages/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| ME-01 | 山脈の声 | Lv.25 | 3,409 | 1 |
| ME-02 | 山脈の声 | 洞察1 Lv.1 | 5,000 | 2 |
| ME-03 | 山脈の声 | 洞察1 Lv.30 | 9,683 | 2 |
| ME-04 | 山脈の声 | 洞察2 Lv.1 | 11,875 | 2 |
| ME-05 | 山脈の声 | 洞察2 Lv.40 | 19,185 | 2 |
| ME-06 | 山脈の声 | 洞察3 Lv.1 | 25,829 | 2 |

## 紹介

> 岩の本源の魔精。全身びしょ濡れの女性。
>
> 沈黙。強情。頑固一徹。まるで不動の山のよう。

## スキルセット 1

ME-01・山脈の声

### パッシブ

**シールド・岩**：バトル開始時、【シールド・岩】を獲得する。シールドが破壊されると、2ターン後に再び【シールド・岩】を獲得する。

**反撃・岩**：攻撃を受けると、反撃する。自身が【シールド・岩】状態の場合、追加で対象に最大HP10%分のジェネシスダメージを与える。

**針反撃**：シールドが破壊されると、1ターンの【気絶】状態になり、さらに2ターンの間、敵全員のクリティカル率が100%アップする。

### スペル

**悲怨・岩・ランク1**：単体攻撃。160%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**懲戒・岩・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**失われた舞い・岩**：範囲攻撃。敵全員に250%のメンタルダメージを与える。対象のHPが10%減少するごとに、この攻撃時の貫通率が10%アップする。

## スキルセット 2

ME-02・山脈の声、ME-03・山脈の声、ME-04・山脈の声、ME-05・山脈の声、ME-06・山脈の声

### パッシブ

**シールド・岩**：バトル開始時、【シールド・岩】を獲得する。シールドが破壊されると、2ターン後に再び【シールド・岩】を獲得する。

**反撃・岩**：攻撃を受けると、反撃する。自身が【シールド・岩】状態の場合、追加で対象に最大HP10%分のジェネシスダメージを与える。

**針反撃**：シールドが破壊されると、1ターンの【気絶】状態になり、さらに2ターンの間、敵全員のクリティカル率が100%アップする。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**悲怨・岩・ランク1**：単体攻撃。160%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**懲戒・岩・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**失われた舞い・岩**：範囲攻撃。敵全員に250%のメンタルダメージを与える。対象のHPが10%減少するごとに、この攻撃時の貫通率が10%アップする。

## 状態

- **シールド・岩**：ダメージを防ぐシールド｡存在する間は自身の反撃を強化する。
- **気絶**：行動不能
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Mineral · Mavka | 岩·露萨尔姬 | 岩·露薩爾姬 | 岩・マフカ | 암석·루살키 |
