---
title: "戦意高揚・リーリャ"
description: "戦意高揚・リーリャは 3RD と深眠域に登場するボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "戦意高揚・リーリャのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Lilya the Militant"
  - "振奮激昂·紅弩箭"
  - "振奋激昂·红弩箭"
  - "의기양양·릴리아"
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
| 本源 | 星、獣、木 |
| ダメージタイプ | リアル |
| 登場する章 | [3RD 物語は何処にもあらず](/ja/enemies/3rd/)、[深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 3RD-15 | ストーリー | 星 | 洞察1 Lv.30 | 15,563 | 1 |
| 3RD-15 | デンジャラスモード | 星 | 洞察1 Lv.40 | 20,416 | 1 |
| 第31期 EX-6・バトル1 | 深眠域 | 獣 | 洞察3 Lv.20 | 133,277 | 2 |
| 第32期 EX-6・バトル1 | 深眠域 | 獣 | 洞察3 Lv.20 | 133,277 | 2 |
| 第35期 EX-6・バトル2 | 深眠域 | 木 | 洞察3 Lv.20 | 158,243 | 3 |
| 第36期 EX-6・バトル2 | 深眠域 | 星 | 洞察3 Lv.20 | 158,243 | 1 |
| 第58期 EX-5・バトル2 | 深眠域 | 木 | 洞察3 Lv.10 | 65,705 | 3 |

## 紹介

> 彼女にとって、これは最高の玩具。
>
> 「財団の石頭たち、たまにはいいことしてくれんじゃん！」これは滅多にない評価である。

## スキルセット 1

3RD-15・ストーリー、3RD-15・デンジャラスモード、第36期 EX-6・バトル2・深眠域

### パッシブ

**リサイクル**：機械が破壊されると、自身のMPが5増える。さらに自身に【ライジングスター】を1スタック付与する。【ライジングスター】が2回までスタックすると、【サイレントパッション】に変化する。

**連続行動Ⅰ**：行動回数+1。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**コモンソリューション・ランク1**：範囲攻撃。敵2体に110%のリアルダメージを与える。またこの攻撃時のクリティカル率+30%、クリティカルダメージ+40%。

**デイリーチョイス・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

### アルティメット

**マニュアルの外**：範囲攻撃。敵全員に275%のリアルダメージを与える。また与えたダメージ×40%分の

HPを回復する。

## スキルセット 2

第31期 EX-6・バトル1・深眠域、第32期 EX-6・バトル1・深眠域

### パッシブ

**リサイクル**：機械が破壊されると、自身のMPが5増える。さらに自身に【ライジングスター】を1スタック付与する。【ライジングスター】が2回までスタックすると、【サイレントパッション】に変化する。

**連続行動Ⅰ**：行動回数+1。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**コモンソリューション・ランク1**：範囲攻撃。敵2体に110%のリアルダメージを与える。またこの攻撃時のクリティカル率+30%、クリティカルダメージ+40%。

**デイリーチョイス・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

### アルティメット

**マニュアルの外**：範囲攻撃。敵全員に275%のリアルダメージを与える。また与えたダメージ×40%分の

HPを回復する。

## スキルセット 3

第35期 EX-6・バトル2・深眠域、第58期 EX-5・バトル2・深眠域

### パッシブ

**リサイクル**：機械が破壊されると、自身のMPが5増える。さらに自身に【ライジングスター】を1スタック付与する。【ライジングスター】が2回までスタックすると、【サイレントパッション】に変化する。

**連続行動Ⅰ**：行動回数+1。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**コモンソリューション・ランク1**：範囲攻撃。敵2体に110%のリアルダメージを与える。またこの攻撃時のクリティカル率+30%、クリティカルダメージ+40%。

**デイリーチョイス・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

### アルティメット

**マニュアルの外**：範囲攻撃。敵全員に275%のリアルダメージを与える。また与えたダメージ×40%分の

HPを回復する。

## 状態

- **ライジングスター**：攻撃時、対象に【めまい】を付与する。2回までスタックすると、【サイレントパッション】に変わる。解除不可。
- **サイレントパッション**：攻撃時、対象に【めまい】を付与する。ダメージボーナス+30%。アルティメット使用不能。（解除不可）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。
- **めまい**：2回までスタックすると、気絶効果に変わる。気絶がすでに存在する場合はその効果の持続ターン+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Lilya the Militant | 振奋激昂·红弩箭 | 振奮激昂·紅弩箭 | 戦意高揚・リーリャ | 의기양양·릴리아 |
