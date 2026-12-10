---
title: "ミールヌイ駐屯地の見張り"
description: "ミールヌイ駐屯地の見張りは明晰域に登場する木と霊本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ミールヌイ駐屯地の見張りのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Mirny Garrison Sentry"
  - "米爾內駐軍哨兵"
  - "米尔内驻军哨兵"
  - "미르니 주둔군 보초병"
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
| 本源 | 木、霊 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第4期 EX-4・バトル2 | 明晰域 | 木 | 洞察3 Lv.45 | 235,647 | 1 |
| 第13期 EX-4・バトル2 | 明晰域 | 霊 | 洞察3 Lv.45 | 309,286 | 2 |

## 紹介

> ミールヌイで真面目に任務についている見張り。
>
> 自分が目撃したものは、絶対にクマではないと固く信じている。

## スキルセット 1

第4期 EX-4・バトル2・明晰域

### パッシブ

**軍用規格**：MPが獲得できなくなる。

ターン開始時または攻撃を受けると、【軍令】を1スタック獲得する（最大6回までスタック可）。

ターン終了時、【軍令】が6スタック以上ある場合、【軍令】を6スタック消費し、アルティメットを1回発動する。

**協調戦術**：アルティメットの発動時、味方に【軍令】を1スタック付与する。離脱時、味方全員の【ステータス上昇】【状態強化】を解除する。

### スペル

**修正射撃・ランク1**：単体バフ。最も攻撃力の高い味方に【瞬発力】1スタック、【強固】1スタックを付与する。

**修正射撃・ランク2**：単体バフ。最も攻撃力の高い味方に【瞬発力】1スタック、【強固】2スタックを付与する。

**徹甲弾・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、2ターンの間、対象のリアル防御力を15%ダウンさせる。

**徹甲弾・ランク2**：単体攻撃。210%のリアルダメージを与える。命中時、2ターンの間、対象のリアル防御力を15%ダウンさせる。

### アルティメット

**協働推進**：単体攻撃。300%のリアルダメージを与える。最も攻撃力の高い味方に【瞬発力】を1スタック付与する。

## スキルセット 2

第13期 EX-4・バトル2・明晰域

### パッシブ

**軍用規格**：MPが獲得できなくなる。

ターン開始時または攻撃を受けると、【軍令】を1スタック獲得する（最大6回までスタック可）。

ターン終了時、【軍令】が6スタック以上ある場合、【軍令】を6スタック消費し、アルティメットを1回発動する。

**協調戦術**：アルティメットの発動時、味方に【軍令】を1スタック付与する。離脱時、味方全員の【ステータス上昇】【状態強化】を解除する。

### スペル

**修正射撃・ランク1**：単体バフ。最も攻撃力の高い味方に【瞬発力】1スタック、【強固】1スタックを付与する。

**修正射撃・ランク2**：単体バフ。最も攻撃力の高い味方に【瞬発力】1スタック、【強固】2スタックを付与する。

**徹甲弾・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、2ターンの間、対象のリアル防御力を15%ダウンさせる。

**徹甲弾・ランク2**：単体攻撃。210%のリアルダメージを与える。命中時、2ターンの間、対象のリアル防御力を15%ダウンさせる。

### アルティメット

**協働推進**：単体攻撃。300%のリアルダメージを与える。最も攻撃力の高い味方に【瞬発力】を1スタック付与する。

## 状態

- **軍令**：発砲許可が下りた。まもなく制限武器を使用する。
- **瞬発力**：攻撃時、ダメージボーナス+25%。（発動すると1スタック減少）
- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Mirny Garrison Sentry | 米尔内驻军哨兵 | 米爾內駐軍哨兵 | ミールヌイ駐屯地の見張り | 미르니 주둔군 보초병 |
