---
title: "白いおんどりの守護者"
description: "白いおんどりの守護者は深眠域に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "White Rooster Guardian"
  - "白公雞衛士"
  - "白公鸡卫士"
  - "수탉 호위병"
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
| 第31期 EX-6・バトル2 | 深眠域 | 洞察3 Lv.20 | 108,076 |
| 第32期 EX-6・バトル2 | 深眠域 | 洞察3 Lv.20 | 108,076 |

## 紹介

> 「白いおんどりに触れてはならない」という戒律から生まれた、具現化した禁条。
>
> ここに、騎士は剣を持って立ちはだかる。騎士は見知らぬ顔で、無口でありながら、頑固で融通が利かない。ここを通り抜ける方法は一つしかない。

## スキル

### パッシブ

**勇敢な鳴き声**：ターン終了時、HP割合が自身より低い味方がいる場合、1ターンの【挑発】状態になる。その後、味方全員のHPを同一割合にする。

**赤とさかの騎士**：リアルダメージを受けると、被ダメージが30%ダウンし、攻撃者にランク1スペルを発動して反撃する。メンタルダメージを受けると、自身に付与されている【挑発】を解除する。

### スペル

**守りの盾・ランク1**：単体攻撃。対象の【ステータス上昇】【状態強化】【カウンター】状態をすべて解除し、200%のリアルダメージを与える。

**戒律の剣・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。その後、自身のMP+1。

### アルティメット

**高騰する宣言**：自己バフ。バトル終了まで【挑発】【白羽の守護者】状態になる。

## 状態

- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **白羽の守護者**：攻撃力+15%、リアル防御力+30%、HP吸収率+30%。【行動阻害】効果を無視し、MPを獲得できない。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| White Rooster Guardian | 白公鸡卫士 | 白公雞衛士 | 白いおんどりの守護者 | 수탉 호위병 |
