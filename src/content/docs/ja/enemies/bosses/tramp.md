---
title: "ホームレス"
description: "ホームレスは明晰域に登場する星と獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ホームレスのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Tramp"
  - "流浪者"
  - "부랑인"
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
| 本源 | 星、獣 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第7期 EX-1・バトル2 | 明晰域 | 星 | 洞察2 Lv.35 | 56,286 | 1 |
| 第15期 EX-1・バトル2 | 明晰域 | 獣 | 洞察2 Lv.35 | 56,286 | 2 |

## 紹介

> 体裁を気にしない放浪者。自分の過ちを直視する勇気がまだない。
>
> 彼はずっと過去に囚われており、色褪せたあの消防士の斧を手放そうとは一度も考えたことがない。

## スキルセット 1

第7期 EX-1・バトル2・明晰域

### パッシブ

**窮地Ⅱ**：自身のHPが30%以下の時、クリティカル率とクリティカルダメージが30%アップする。

### スペル

**他人否定・ランク1**：単体攻撃。200%のリアルダメージを与える。

**他人否定・ランク2**：単体攻撃。200%のリアルダメージを与える。命中時、対象に1ターンの【流血】状態を付与する。

**自己満足・ランク1**：単体攻撃。160%のリアルダメージを与える。またこの攻撃時のHP吸収率が30%アップする。

**自己満足・ランク2**：単体攻撃。240%のリアルダメージを与える。またこの攻撃時のHP吸収率が30%アップする。

### アルティメット

**過去の悪夢**：範囲攻撃。敵全員の全ての【ステータス上昇】【状態強化】を解除し、320%のリアルダメージを与える。

## スキルセット 2

第15期 EX-1・バトル2・明晰域

### パッシブ

**窮地Ⅱ**：自身のHPが30%以下の時、クリティカル率とクリティカルダメージが30%アップする。

### スペル

**他人否定・ランク1**：単体攻撃。200%のリアルダメージを与える。

**他人否定・ランク2**：単体攻撃。200%のリアルダメージを与える。命中時、対象に1ターンの【流血】状態を付与する。

**自己満足・ランク1**：単体攻撃。160%のリアルダメージを与える。またこの攻撃時のHP吸収率が30%アップする。

**自己満足・ランク2**：単体攻撃。240%のリアルダメージを与える。またこの攻撃時のHP吸収率が30%アップする。

### アルティメット

**過去の悪夢**：範囲攻撃。敵全員の全ての【ステータス上昇】【状態強化】を解除し、320%のリアルダメージを与える。

## 状態

- **流血**：行動終了後、発動者の攻撃力×100%のジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Tramp | 流浪者 | 流浪者 | ホームレス | 부랑인 |
