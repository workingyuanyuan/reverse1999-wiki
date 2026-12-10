---
title: "ロボットⅠ型"
description: "ロボットⅠ型は明晰域に登場する獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Robot Type I"
  - "機器人Ⅰ型"
  - "机器人Ⅰ型"
  - "로봇Ⅰ형"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekWalk_2HeartResultView.lua（明晰域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 獣 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第8期 EX-3・バトル1 | 明晰域 | 洞察3 Lv.20 | 250,451 |

## 紹介

> 「新人類」警備会社の警備型ロボット。安価で、一般市民に広く受け入れられている。
>
> 画期的なプロトタイプとして、同僚を遥かにしのぐ記念碑的な意義を持つ。

## スキル

### パッシブ

**機体補強Ⅰ**：受けるリアルダメージが10%ダウンする。

### スペル

**規定違反警告・ランク1**：単体攻撃。200%のリアルダメージを与える。

**規定違反警告・ランク2**：単体攻撃。300%のリアルダメージを与える。

**威嚇制止・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**威嚇制止・ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### アルティメット

**制圧型システムα**：範囲攻撃。敵全員の全ての【ステータス上昇】【状態強化】【カウンター】状態を解除し、300%のリアルダメージを与える。

## 状態

- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Robot Type I | 机器人Ⅰ型 | 機器人Ⅰ型 | ロボットⅠ型 | 로봇Ⅰ형 |
