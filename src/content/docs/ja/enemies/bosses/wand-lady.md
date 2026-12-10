---
title: "レディ・ワンド"
description: "レディ・ワンドは 1ST 、深眠域と明晰域に登場するボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レディ・ワンドのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Wand Lady"
  - "月杖女士"
  - "미스 문완드"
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
  - title: "Reverse: 1999 Story Compendium、commit 32bb097：メインストーリーのステージの順序（ステージコード）"
    url: https://github.com/VioletWilde/Reverse1999-Story-Compendium/tree/32bb0978c14b933df871cfc60f745fd2b5af9d6c
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 木、獣、岩 |
| ダメージタイプ | メンタル |
| 登場する章 | [1ST われらの時代](/ja/enemies/1st/)、[深眠域](/ja/enemies/limbo/)、[明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 1ST-16 | ストーリー | 木 | Lv.18 | 8,010 | 1 |
| 1ST-16 | デンジャラスモード | 木 | Lv.30 | 10,998 | 2 |
| 第25期 EX-6・バトル1 | 深眠域 | 獣 | 洞察3 Lv.20 | 201,085 | 3 |
| 第26期 EX-6・バトル1 | 深眠域 | 獣 | 洞察3 Lv.20 | 201,085 | 3 |
| 第1期 EX-3・バトル2 | 明晰域 | 岩 | 洞察3 Lv.20 | 87,136 | 4 |
| 第11期 EX-4・バトル1 | 明晰域 | 木 | 洞察3 Lv.45 | 367,553 | 5 |

## 紹介

> 三日月の魔法の杖を持った女性。
>
> 彼女はどこにでも現れ、木とつるを鋭く響かせて襲って来る。

## スキルセット 1

1ST-16・ストーリー

### パッシブ

**静黙来たれり**：一定間隔でランダムな敵1体を【石化】状態にする。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**風がここに止んで・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**風がここに止んで・ランク2**：単体攻撃。200%のメンタルダメージを与える。命中時、対象に1ターンの【石化】状態を付与する。

**木がここに生えて・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

**木がここに生えて・ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

### アルティメット

**騒然たる月の下で**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## スキルセット 2

1ST-16・デンジャラスモード

### パッシブ

**静黙来たれり**：一定間隔でランダムな敵1体を【石化】状態にする。

**高揚する気持ちⅠ**：ターン開始時、攻撃力と与ダメージが1%アップする。（スタック可）

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**風がここに止んで・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**風がここに止んで・ランク2**：単体攻撃。200%のメンタルダメージを与える。命中時、対象に1ターンの【石化】状態を付与する。

**木がここに生えて・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

**木がここに生えて・ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

### アルティメット

**騒然たる月の下で**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## スキルセット 3

第25期 EX-6・バトル1・深眠域、第26期 EX-6・バトル1・深眠域

### パッシブ

**茨の言語**：攻撃を受けた後、自身の攻撃力×50%のジェネシスダメージを反射する。

**連続行動Ⅰ**：行動回数+1。

### スペル

**風がここに止んで・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**風がここに止んで・ランク2**：単体攻撃。200%のメンタルダメージを与える。命中時、対象に1ターンの【石化】状態を付与する。

**木がここに生えて・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

**木がここに生えて・ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

### アルティメット

**騒然たる月の下で**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## スキルセット 4

第1期 EX-3・バトル2・明晰域

### パッシブ

**静黙来たれり**：一定間隔でランダムな敵1体を【石化】状態にする。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**風がここに止んで・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**風がここに止んで・ランク2**：単体攻撃。200%のメンタルダメージを与える。命中時、対象に1ターンの【石化】状態を付与する。

**木がここに生えて・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

**木がここに生えて・ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

### アルティメット

**騒然たる月の下で**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## スキルセット 5

第11期 EX-4・バトル1・明晰域

### パッシブ

**静黙来たれり**：一定間隔でランダムな敵1体を【石化】状態にする。

**高揚する気持ちⅠ**：ターン開始時、攻撃力と与ダメージが1%アップする。（スタック可）

### スペル

**風がここに止んで・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**風がここに止んで・ランク2**：単体攻撃。200%のメンタルダメージを与える。命中時、対象に1ターンの【石化】状態を付与する。

**木がここに生えて・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

**木がここに生えて・ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。また自身のHPを与えたダメージ×20%分回復する。

### アルティメット

**騒然たる月の下で**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## 状態

- **石化**：行動不能。リアルダメージを受けると解除される。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Wand Lady | 月杖女士 | 月杖女士 | レディ・ワンド | 미스 문완드 |
