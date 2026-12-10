---
title: "ミュータントネズミの群れ"
description: "ミュータントネズミの群れは明晰域に登場するボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ミュータントネズミの群れのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Mutant Rats"
  - "變異鼠群"
  - "变异鼠群"
  - "변이 쥐 떼"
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
| 本源 | 知、霊、木 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第4期 EX-3・バトル1 | 明晰域 | 知 | 洞察3 Lv.20 | 121,056 | 1 |
| 第14期 EX-3・バトル2 | 明晰域 | 霊 | 洞察3 Lv.20 | 154,682 | 2 |
| 第22期 EX-3・バトル1 | 明晰域 | 木 | 洞察3 Lv.20 | 181,056 | — |

## 紹介

> 集まるネズミの群れ。あるいは別の何か。
>
> しっぽで結び目を作るのは、暗黒に身をかためる放浪者の術であるはずだが、しかし何事にも例外はある。これは学問とは関係ない。

## スキルセット 1

第4期 EX-3・バトル1・明晰域

### パッシブ

**毒性病理**：攻撃の命中時、対象に1ターンの【中毒】状態を付与し、ターン終了時に発動者の攻撃力×30%分のジェネシスダメージを与える。離脱時、敵全員の【中毒】状態を解除する。

**毒性拡散**：付与した【中毒】状態の持続ターン+1。

### スペル

**有害硬質・ランク1**：単体攻撃。100%のリアルダメージを与える。命中時、対象に2ターンの【中毒】状態を付与し、毎ターンの終了時に発動者の攻撃力×40%分のジェネシスダメージを与える。

**有害硬質・ランク2**：単体攻撃。150%のリアルダメージを与える。命中時、対象に3ターンの【中毒】状態を付与し、毎ターンの終了時に発動者の攻撃力×40%分のジェネシスダメージを与える。

**本能行動・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時の貫通率が40%アップする。

**本能行動・ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時の貫通率が40%アップする。

### アルティメット

**空気清浄作戦**：範囲攻撃。敵全員に300%のリアルダメージを与える。命中時、対象が【中毒】状態の場合、その効果をさらに1ターン延長する。

## スキルセット 2

第14期 EX-3・バトル2・明晰域

### パッシブ

**毒性病理**：攻撃の命中時、対象に1ターンの【中毒】状態を付与し、ターン終了時に発動者の攻撃力×30%分のジェネシスダメージを与える。離脱時、敵全員の【中毒】状態を解除する。

**毒性拡散**：付与した【中毒】状態の持続ターン+1。

### スペル

**有害硬質・ランク1**：単体攻撃。100%のリアルダメージを与える。命中時、対象に2ターンの【中毒】状態を付与し、毎ターンの終了時に発動者の攻撃力×40%分のジェネシスダメージを与える。

**有害硬質・ランク2**：単体攻撃。150%のリアルダメージを与える。命中時、対象に3ターンの【中毒】状態を付与し、毎ターンの終了時に発動者の攻撃力×40%分のジェネシスダメージを与える。

**本能行動・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時の貫通率が40%アップする。

**本能行動・ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時の貫通率が40%アップする。

### アルティメット

**空気清浄作戦**：範囲攻撃。敵全員に300%のリアルダメージを与える。命中時、対象が【中毒】状態の場合、その効果をさらに1ターン延長する。

## 状態

- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Mutant Rats | 变异鼠群 | 變異鼠群 | ミュータントネズミの群れ | 변이 쥐 떼 |
