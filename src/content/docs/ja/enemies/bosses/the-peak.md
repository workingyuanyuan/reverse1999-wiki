---
title: "ビルの頂点"
description: "ビルの頂点は深眠域に登場する獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "The Peak"
  - "大廈的頂點"
  - "大厦的顶点"
  - "건물 꼭대기"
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
| 本源 | 獣 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第49期 EX-6・バトル1 | 深眠域 | 洞察3 Lv.20 | 128,815 |

## 紹介

> 彼女はいつも、窮地から最善の対策を見つけられる。彼女曰く、波が大きいほど、トップにたどり着く可能性が高いそうだ。

## スキル

### パッシブ

**寒候期**：バトル開始及びターン終了時に【氷結】状態になる。自身が【氷結】状態の場合、ダメージ軽減+15%。

**新たな手段**：2ターンの開始ごとに、【氷結】状態の場合、自身に【気合い】を1スタック付与する（スタック可能）。【氷結】状態ではない場合、【新しい波】を発動する。

**講演家**：バトル開始時、自身のMP+5。

### スペル

**古い考え・ランク1**：単体攻撃。120%のリアルダメージを与え、追加で自身のリアル防御力×80%のジェネシスダメージを与える。

**古い考え・ランク2**：単体攻撃。180%のリアルダメージを与え、追加で自身のリアル防御力×120%のジェネシスダメージを与える。攻撃後、自身が【シールド】状態の場合、自身のMPが1増える。

**新しい波・ランク1**：範囲バフ。2ターンの間、味方全員に発動者のリアル防御力×150%分の【シールド】を付与する。

**新しい波・ランク2**：範囲バフ。2ターンの間、味方全員に発動者のリアル防御力×225%分の【シールド】を付与する。

### アルティメット

**未来は目と鼻の先**：自己カウンター。2ターンの間、【挑発】と【ファングパートナー】状態になる。行動阻害を無効にし、さらに攻撃を受けると反撃し、100%のリアルダメージとリアル防御力×100%のジェネシスダメージを与える。

## 状態

- **氷結**：行動不能。メンタルダメージを受けると解除される。
- **気合い**：与ダメージが5%アップする。（最大50回までスタック可能、解除不可）
- **新しい波**：範囲バフ。2ターンの間、味方全員に発動者のリアル防御力×225%分の【シールド】を付与する。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。
- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **ファングパートナー**：【行動阻害】の影響を受けない。攻撃を受けると反撃する。この反撃は1回の追加行動とみなされる。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| The Peak | 大厦的顶点 | 大廈的頂點 | ビルの頂点 | 건물 꼭대기 |
