---
title: "「職人」"
description: "「職人」は明晰域に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "\"Craftsman\""
  - "“工匠”"
  - "‘공예가’"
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
| 本源 | 星 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第7期 EX-4・バトル2 | 明晰域 | 洞察3 Lv.45 | 374,031 |

## 紹介

> 怪しげな職人。
>
> 彼らが作っているものは、どうやら神々に捧げるものではないようだ。

## スキル

### パッシブ

**コスモスの同一**：攻撃時、フィールド上の味方1体につき、与ダメージが10%アップし、クリティカル率が15%アップする。

**コスモスのために**：バトル開始時及び3ターンごとに、【至高のコスモス】を獲得する。【暗殺】攻撃を受けると解除される。

### スペル

**「彫刻」・ランク1**：単体攻撃。160%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で80%のリアルダメージを与える。

**「彫刻」・ランク2**：単体攻撃。240%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で80%のリアルダメージを与える。

**「塑造」・ランク1**：単体攻撃。200%のリアルダメージを与える。命中時、対象に【鈍化】を2スタック付与する。

**「塑造」・ランク2**：単体攻撃。300%のリアルダメージを与える。命中時、対象に【鈍化】を2スタック付与する。

### アルティメット

**コスモスの切断**：範囲攻撃。敵全員に250%のリアルダメージを与える。命中時、2ターンの間、対象のクリティカル防御力を30%ダウンさせる。

## 状態

- **至高のコスモス**：スペル威力が40%アップし、貫通率が30%アップする。
- **暗殺**：対象とのクリティカルテクニックの差100点につき、この攻撃時の最終ダメージボーナスが5%アップする。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **鈍化**：与ダメージが25%ダウンする。（スペルクリティカル発生後、1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| "Craftsman" | “工匠” | “工匠” | 「職人」 | ‘공예가’ |
