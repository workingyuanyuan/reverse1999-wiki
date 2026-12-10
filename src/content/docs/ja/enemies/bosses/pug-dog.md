---
title: "野良犬"
description: "野良犬は深眠域に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Pug Dog"
  - "癩皮狗"
  - "癞皮狗"
  - "퍼그"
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
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第61期 EX-5・バトル2 | 深眠域 | 洞察3 Lv.10 | 68,983 |

## 紹介

> 経験豊富な闇市の仲介人。
>
> 買い手に最も適した神秘学製品を探し、神秘学製品に最も気前の良い買い手を探す。

## スキル

### パッシブ

**窮鼠猫を噛む**：行動後、自身が【気合い】を1スタック獲得する。アルティメットの場合、追加で【気合い】を1スタック獲得する。

**連続行動Ⅰ**：行動回数+1。

### スペル

**血まみれの帳簿・ランク1**：単体攻撃。200%のリアルダメージを与える。命中時、対象に1ターンの【流血】状態を付与する。

**血まみれの帳簿・ランク2**：単体攻撃。300%のリアルダメージを与える。命中時、対象に2ターンの【流血】状態を付与する。

**命がけの生計・ランク1**：単体攻撃。200%のリアルダメージを与える。攻撃時、対象が【流血】状態の場合、与ダメージが40%アップする。

**命がけの生計・ランク2**：単体攻撃。300%のリアルダメージを与える。攻撃時、対象が【流血】状態の場合、与ダメージが40%アップする。

### アルティメット

**証拠隠滅は早めに！**：範囲攻撃。400%のリアルダメージを与える。攻撃時、対象が【流血】状態の場合、命がけの生計を1回発動する。

## 状態

- **気合い**：与ダメージが5%アップする。（最大50回までスタック可能、解除不可）
- **流血**：行動終了後、発動者の攻撃力×100%のジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Pug Dog | 癞皮狗 | 癩皮狗 | 野良犬 | 퍼그 |

## 版による違い

- グローバル版クライアントでは、第61期 EX-5・バトル2の野良犬の本源は獣。
