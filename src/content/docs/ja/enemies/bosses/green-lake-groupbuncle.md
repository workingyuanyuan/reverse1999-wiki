---
title: "レイクミドロカーバンクルの群れ"
description: "レイクミドロカーバンクルの群れは明晰域に登場する木と岩本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レイクミドロカーバンクルの群れのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Green Lake Groupbuncle"
  - "綠湖卡邦克魯群"
  - "绿湖卡邦克鲁群"
  - "그린 레이크 카벙클 무리"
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
| 本源 | 木、岩 |
| ダメージタイプ | メンタル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第2期 EX-2・バトル2 | 明晰域 | 木 | 洞察3 Lv.1 | 78,854 | 1 |
| 第18期 EX-2・バトル1 | 明晰域 | 岩 | 洞察3 Lv.1 | 78,854 | 2 |

## 紹介

> ダストを楽しむ魔精の群れ。
>
> 木の枝と金属のガラクタを収集する癖があるようだ。

## スキルセット 1

第2期 EX-2・バトル2・明晰域

### パッシブ

**汚染付与Ⅰ**：攻撃する時、対象のHPが30%以下の場合、対象に追加で1ターンの【汚染】を1スタック付与する。

### スペル

**下水道でばたばた・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**下水道でばたばた・ランク2**：単体攻撃。250%のメンタルダメージを与える。

**灌木ごちゃごちゃ・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。命中時、1ターンの間、対象に【汚染】を1スタック付与する。

**灌木ごちゃごちゃ・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与える。命中時、1ターンの間、対象に【汚染】を1スタック付与する。

### アルティメット

**一緒に遊ぼう、霊園で**：単体攻撃。400%のメンタルダメージを与える。対象が【汚染】状態の場合、追加で200%のメンタルダメージを与える。

## スキルセット 2

第18期 EX-2・バトル1・明晰域

### パッシブ

**汚染付与Ⅰ**：攻撃する時、対象のHPが30%以下の場合、対象に追加で1ターンの【汚染】を1スタック付与する。

### スペル

**下水道でばたばた・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**下水道でばたばた・ランク2**：単体攻撃。250%のメンタルダメージを与える。

**灌木ごちゃごちゃ・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。命中時、1ターンの間、対象に【汚染】を1スタック付与する。

**灌木ごちゃごちゃ・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与える。命中時、1ターンの間、対象に【汚染】を1スタック付与する。

### アルティメット

**一緒に遊ぼう、霊園で**：単体攻撃。400%のメンタルダメージを与える。対象が【汚染】状態の場合、追加で200%のメンタルダメージを与える。

## 状態

- **汚染**：行動終了後、発動者の攻撃力×20%のジェネシスダメージを受ける。（スタック可）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Green Lake Groupbuncle | 绿湖卡邦克鲁群 | 綠湖卡邦克魯群 | レイクミドロカーバンクルの群れ | 그린 레이크 카벙클 무리 |
