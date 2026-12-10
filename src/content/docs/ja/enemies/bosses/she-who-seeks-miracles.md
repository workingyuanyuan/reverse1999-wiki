---
title: "神跡を追い求める少女"
description: "神跡を追い求める少女は深眠域に登場する獣と木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "神跡を追い求める少女のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "She Who Seeks Miracles"
  - "追尋神跡的少女"
  - "追寻神迹的少女"
  - "기적을 쫓는 소녀"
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
| 本源 | 獣、木 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第48期 EX-7・バトル2 | 深眠域 | 獣 | 洞察3 Lv.45 | 264,638 | 1 |
| 第60期 EX-7・バトル2 | 深眠域 | 木 | 洞察3 Lv.45 | 304,638 | 2 |

## 紹介

> 夢の中、彼女はまた目にした。仲間が無へと変わりゆく様を、ただ無力に見つめる弱い自分を。
>
> 目覚めると、その足取りはさらに力強いものになっていた。

## スキルセット 1

第48期 EX-7・バトル2・深眠域

### パッシブ

**神跡の導き**：バトル開始時、【神跡】を10スタック獲得する。自身が【神跡の導き】状態ではない場合、アルティメットを発動する。【神跡の導き】状態の場合、アルティメットの攻撃を合計で3回受けた後、【神跡の導き】を解除し、1ターンの【茫然】状態になる。

### スペル

**真理の外・ランク1**：単体攻撃。100%のメンタルダメージを与える。この攻撃時、追加で対象の攻撃力×50%分のジェネシスダメージを与える。

**定められた運命・ランク1**：範囲攻撃。敵2体に100%のメンタルダメージを与える。この攻撃時、追加で対象の残りHP×10%分のジェネシスダメージを与える。

### アルティメット

**具体的で明るいもの**：自己バフ。【神跡の導き】状態になる。

## スキルセット 2

第60期 EX-7・バトル2・深眠域

### パッシブ

**神跡の導き**：バトル開始時、【神跡】を10スタック獲得する。自身が【神跡の導き】状態ではない場合、アルティメットを発動する。【神跡の導き】状態の場合、アルティメットの攻撃を合計で3回受けた後、【神跡の導き】を解除し、1ターンの【茫然】状態になる。

### スペル

**真理の外・ランク1**：単体攻撃。100%のメンタルダメージを与える。この攻撃時、追加で対象の攻撃力×50%分のジェネシスダメージを与える。

**定められた運命・ランク1**：範囲攻撃。敵2体に100%のメンタルダメージを与える。この攻撃時、追加で対象の残りHP×10%分のジェネシスダメージを与える。

### アルティメット

**具体的で明るいもの**：自己バフ。【神跡の導き】状態になる。

## 状態

- **神跡**：10/20/30スタックになると、\[旅立ち\]/\[旅路\]/\[権力\]を獲得する。（解除不可）
- **神跡の導き**：被ダメージが30%ダウンする。ターン開始時、\[神跡\]を5スタック獲得する。ターン終了時、スペル\[苦難と信仰の道\]を発動する。
- **茫然**：行動不能、MPを獲得しなくなる。
- **旅立ち**：ターン開始時、自身のマイナス効果を解除する。味方が瀕死状態になると、味方に最大HPの50%分のHPを回復させ、自身が\[神跡\]を3スタック失う。
- **旅路**：攻撃を受けた時、\[神跡\]1スタックにつき、ダメージ軽減が2%アップする。
- **権力**：ターン開始時、\[神跡\]を5スタック消費し、敵全員のプラス効果を解除し、対象が最大HPの30%分のHPを失う。
- **苦難と信仰の道**：範囲攻撃。敵全員に100%のメンタルダメージを与える。この攻撃時、追加で対象の攻撃力×25%分と残りHP×5%分のジェネシスダメージを与える。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| She Who Seeks Miracles | 追寻神迹的少女 | 追尋神跡的少女 | 神跡を追い求める少女 | 기적을 쫓는 소녀 |
