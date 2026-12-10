---
title: "レジャース"
description: "レジャースは深眠域に登場する木と獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レジャースのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Legers"
  - "萊格斯"
  - "莱格斯"
  - "레거스"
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
| 本源 | 木、獣 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第39期 EX-6・バトル2 | 深眠域 | 木 | 洞察3 Lv.20 | 80,434 | 1 |
| 第40期 EX-6・バトル2 | 深眠域 | 獣 | 洞察3 Lv.20 | 80,434 | 2 |
| 第59期 EX-7・バトル1 | 深眠域 | 木 | 洞察3 Lv.45 | 200,434 | 1 |

## スキルセット 1

第39期 EX-6・バトル2・深眠域、第59期 EX-7・バトル1・深眠域

### パッシブ

**辣腕家**：バトル開始時、ランダムな敵1体に3ターンの【痕跡】を付与する。フィールド上に存在する味方1体につき、自身の行動回数+1、被ダメージが30%ダウンする。

### スペル

**死神のキス・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**死神のキス・ランク2**：単体攻撃。220%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**家族の名において・ランク1**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが20%アップする。

**家族の名において・ランク2**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが30%アップする。

### アルティメット

**生殺与奪の権利**：範囲攻撃。敵全員に150%のリアルダメージを与える。攻撃後、最も残りHPの低い敵に3ターンの【痕跡】状態を付与する。

## スキルセット 2

第40期 EX-6・バトル2・深眠域

### パッシブ

**辣腕家**：バトル開始時、ランダムな敵1体に3ターンの【痕跡】を付与する。フィールド上に存在する味方1体につき、自身の行動回数+1、被ダメージが30%ダウンする。

### スペル

**死神のキス・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**死神のキス・ランク2**：単体攻撃。220%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**家族の名において・ランク1**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが20%アップする。

**家族の名において・ランク2**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが30%アップする。

### アルティメット

**生殺与奪の権利**：範囲攻撃。敵全員に150%のリアルダメージを与える。攻撃後、最も残りHPの低い敵に3ターンの【痕跡】状態を付与する。

## 状態

- **痕跡**：付与されている場合、一部攻撃の優先対象となる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Legers | 莱格斯 | 萊格斯 | レジャース | 레거스 |
