---
title: "レイクミドロの悪夢（ボス）"
description: "レイクミドロの悪夢（ボス）は深眠域に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レイクミドロの悪夢（ボス）のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "A Nightmare at Green Lake (Boss)"
  - "綠湖噩夢（首領）"
  - "绿湖噩梦（首领）"
  - "그린 레이크의 악몽 (보스)"
  - "A Nightmare at Green Lake"
  - "綠湖噩夢"
  - "绿湖噩梦"
  - "レイクミドロの悪夢"
  - "그린 레이크의 악몽"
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
| 本源 | 木 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 第27期 EX-6・バトル2 | 深眠域 | 洞察3 Lv.20 | 201,085 | 1 |
| 第28期 EX-6・バトル2 | 深眠域 | 洞察3 Lv.20 | 201,085 | 2 |

## 紹介

> レイクミドロに生息する精霊。
>
> 甘くて軽やかで、白いコケの下にある土からは忠実な友情が生えてくる。

## スキルセット 1

第27期 EX-6・バトル2・深眠域

### パッシブ

**連続行動Ⅰ**：行動回数+1。

**阻害無効**：【行動阻害】の影響を受けない。

**仲間集め**：ターン終了時にお友だちを1匹召喚する。味方の離脱時、残りHPの7%を失い、MP+1。

**悪夢の終章**：レイクミドロの悪夢が強化され、通常スペルの発動後に追加で1回攻撃する。

### スペル

**行っちゃダメ！・ランク1**：単体攻撃。200%のリアルダメージを与える。命中時、1ターンの間、対象に【汚染】を2スタック付与する。

**親友〜・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。命中時、1ターンの間、対象に【汚染】を1スタック付与する。

### アルティメット

**最も気前がいい引き留め**：範囲攻撃。敵全員に300%のリアルダメージを与える。

## スキルセット 2

第28期 EX-6・バトル2・深眠域

### パッシブ

**連続行動Ⅰ**：行動回数+1。

**阻害無効**：【行動阻害】の影響を受けない。

**仲間集め**：ターン終了時にお友だちを1匹召喚する。味方の離脱時、残りHPの7%を失い、MP+1。

**悪夢の終章**：レイクミドロの悪夢が強化され、通常スペルの発動後に追加で1回攻撃する。

### スペル

**行っちゃダメ！・ランク1**：単体攻撃。200%のリアルダメージを与える。命中時、1ターンの間、対象に【汚染】を2スタック付与する。

**親友〜・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。命中時、1ターンの間、対象に【汚染】を1スタック付与する。

### アルティメット

**最も気前がいい引き留め**：範囲攻撃。敵全員に300%のリアルダメージを与える。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **汚染**：行動終了後、発動者の攻撃力×20%のジェネシスダメージを受ける。（スタック可）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| A Nightmare at Green Lake | 绿湖噩梦 | 綠湖噩夢 | レイクミドロの悪夢 | 그린 레이크의 악몽 |
