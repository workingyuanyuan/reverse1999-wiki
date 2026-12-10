---
title: "占い妖精"
description: "占い妖精は明晰域に登場する木と知本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "占い妖精のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Divination Sprite"
  - "占卜妖精"
  - "점술 요정"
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
| 本源 | 木、知 |
| ダメージタイプ | メンタル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第5期 EX-4・バトル1 | 明晰域 | 木 | 洞察3 Lv.45 | 455,766 | 1 |
| 第10期 EX-3・バトル2 | 明晰域 | 知 | 洞察3 Lv.20 | 254,707 | 2 |
| 第11期 EX-3・バトル1 | 明晰域 | 木 | 洞察3 Lv.20 | 469,198 | 3 |
| 第13期 EX-3・バトル2 | 明晰域 | 知 | 洞察3 Lv.20 | 254,707 | 2 |
| 第15期 EX-3・バトル2 | 明晰域 | 木 | 洞察3 Lv.20 | 254,707 | 3 |
| 第22期 EX-4・バトル1 | 明晰域 | 知 | 洞察3 Lv.45 | 605,766 | 2 |

## 紹介

> 光と香りの行方を追う小さな妖精。狡猾で頭が切れ、誰にも止められない。
>
> あなたのスパイスボックスを守るためならどんなことでもする。

## スキルセット 1

第5期 EX-4・バトル1・明晰域

### パッシブ

**やんちゃな性格**：ターン開始時、【止まらない遊び】を獲得する。相性不利な攻撃を3回受けると、【止まらない遊び】が解除される。

**負けず劣らず**：自身のHPが味方より20%減少するごとに、与ダメージが15%アップし、被ダメージが15%ダウンする。

**連続行動Ⅰ**：行動回数+1。

**あざける夢**：偶数ターン開始時、1ターンの【挑発】を獲得する。

### スペル

**弾き弓の悪ふざけ・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**弾き弓の悪ふざけ・ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象に1ターンの【盲目】状態を付与する。

**落石歓送会・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**落石歓送会・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与える。命中時、対象に1ターンの【恐怖】状態を付与する。

### アルティメット

**戦慄させるトリック**：範囲攻撃。敵全員に250%のメンタルダメージを与える。命中時、メインターゲットに2ターンの【封印】状態を付与する。

## スキルセット 2

第10期 EX-3・バトル2・明晰域、第13期 EX-3・バトル2・明晰域、第22期 EX-4・バトル1・明晰域

### パッシブ

**やんちゃな性格**：ターン開始時、【止まらない遊び】を獲得する。相性不利な攻撃を3回受けると、【止まらない遊び】が解除される。

**負けず劣らず**：自身のHPが味方より20%減少するごとに、与ダメージが15%アップし、被ダメージが15%ダウンする。

### スペル

**弾き弓の悪ふざけ・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**弾き弓の悪ふざけ・ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象に1ターンの【盲目】状態を付与する。

**落石歓送会・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**落石歓送会・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与える。命中時、対象に1ターンの【恐怖】状態を付与する。

### アルティメット

**戦慄させるトリック**：範囲攻撃。敵全員に250%のメンタルダメージを与える。命中時、メインターゲットに2ターンの【封印】状態を付与する。

## スキルセット 3

第11期 EX-3・バトル1・明晰域、第15期 EX-3・バトル2・明晰域

### パッシブ

**やんちゃな性格**：ターン開始時、【止まらない遊び】を獲得する。相性不利な攻撃を3回受けると、【止まらない遊び】が解除される。

**負けず劣らず**：自身のHPが味方より20%減少するごとに、与ダメージが15%アップし、被ダメージが15%ダウンする。

### スペル

**弾き弓の悪ふざけ・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**弾き弓の悪ふざけ・ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象に1ターンの【盲目】状態を付与する。

**落石歓送会・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**落石歓送会・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与える。命中時、対象に1ターンの【恐怖】状態を付与する。

### アルティメット

**戦慄させるトリック**：範囲攻撃。敵全員に250%のメンタルダメージを与える。命中時、メインターゲットに2ターンの【封印】状態を付与する。

## 状態

- **止まらない遊び**：HPが0になる攻撃を受けても踏み止まり、最大HP30%分のHPを回復し、MPを全て失う。（最大1回まで発動）
- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **盲目**：単体攻撃時、ダメージボーナス-30%。
- **恐怖**：ターン終了時、MP-1。
- **封印**：アルティメットが使用不能。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Divination Sprite | 占卜妖精 | 占卜妖精 | 占い妖精 | 점술 요정 |
