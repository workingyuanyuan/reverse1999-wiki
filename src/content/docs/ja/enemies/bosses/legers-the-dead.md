---
title: "死者レジャース"
description: "死者レジャースは残響の島、深眠域と明晰域に登場するボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "死者レジャースのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Legers the Dead"
  - "死人萊格斯"
  - "死人莱格斯"
  - "데드맨 레거스"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerConfig.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerEpisodeMo.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekWalk_2HeartResultView.lua（明晰域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json, weekwalk_ver2.json, weekwalk_ver2_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "Reverse: 1999 Wiki (Fandom)、Legers the Dead (Enemy)、版 109489"
    url: https://reverse1999.fandom.com/wiki/Legers_the_Dead_(Enemy)?oldid=109489
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 岩、霊、木、星 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/)、[深眠域](/ja/enemies/limbo/)、[明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 原始の歓楽 9 | 残響の島 | 岩 | 洞察3 Lv.35 | 197,910 | 1 |
| 原始の歓楽 10 | 残響の島 | 岩 | 洞察3 Lv.40 | 302,292 | 1 |
| 第51期 EX-6・バトル1 | 深眠域 | 霊 | 洞察3 Lv.20 | 110,770 | 2 |
| 第53期 EX-6・バトル1 | 深眠域 | 木 | 洞察3 Lv.20 | 126,594 | 3 |
| 第56期 EX-6・バトル2 | 深眠域 | 星 | 洞察3 Lv.20 | 187,679 | 4 |
| 第1期 EX-4・バトル2 | 明晰域 | 岩 | 洞察3 Lv.45 | 514,574 | 5 |
| 第11期 EX-4・バトル2 | 明晰域 | 星 | 洞察3 Lv.45 | 606,445 | 4 |

## 紹介

> サンフランシスコを席巻するマフィアの伝説。
>
> 初めて引き金を引いた瞬間、彼は湧き出す権力の波を感じた。それは人を夢中にさせ、陶酔させ、一度味わったら決して手放せないものだった。

## スキルセット 1

原始の歓楽 9・残響の島、原始の歓楽 10・残響の島

### パッシブ

**恐怖の伝説**：バトル開始時及び5ターンごとに、3ターンの陣法【生殺予奪】を配置する。【生殺予奪】の持続中、自身が毎ターンに受けた最初の3回のダメージは味方全員で分担する。

### スペル

**死神のキス・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**死神のキス・ランク2**：単体攻撃。220%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**家族の名において・ランク1**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが20%アップする。

**家族の名において・ランク2**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが30%アップする。

### アルティメット

**生殺与奪の権利**：範囲攻撃。敵全員に150%のリアルダメージを与える。攻撃後、最も残りHPの低い敵に3ターンの【痕跡】状態を付与する。

## スキルセット 2

第51期 EX-6・バトル1・深眠域

### パッシブ

**辣腕家**：バトル開始時、ランダムな敵1体に3ターンの【痕跡】を付与する。フィールド上に存在する味方1体につき、自身の行動回数+1、被ダメージが30%ダウンする。

### スペル

**死神のキス・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**死神のキス・ランク2**：単体攻撃。220%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**家族の名において・ランク1**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが20%アップする。

**家族の名において・ランク2**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが30%アップする。

### アルティメット

**生殺与奪の権利**：範囲攻撃。敵全員に150%のリアルダメージを与える。攻撃後、最も残りHPの低い敵に3ターンの【痕跡】状態を付与する。

## スキルセット 3

第53期 EX-6・バトル1・深眠域

### パッシブ

**辣腕家**：バトル開始時、ランダムな敵1体に3ターンの【痕跡】を付与する。フィールド上に存在する味方1体につき、自身の行動回数+1、被ダメージが30%ダウンする。

**レジャースのパッシブスキル**：ターン開始時、フィールド上に存在する味方1体につき、行動回数+1。

**レジャースのパッシブスキル**：フィールド上に存在する味方1体につき、被ダメージが30%ダウンする。

### スペル

**死神のキス・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**死神のキス・ランク2**：単体攻撃。220%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**家族の名において・ランク1**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが20%アップする。

**家族の名において・ランク2**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが30%アップする。

### アルティメット

**生殺与奪の権利**：範囲攻撃。敵全員に150%のリアルダメージを与える。攻撃後、最も残りHPの低い敵に3ターンの【痕跡】状態を付与する。

## スキルセット 4

第56期 EX-6・バトル2・深眠域、第11期 EX-4・バトル2・明晰域

### パッシブ

**辣腕家**：バトル開始時、ランダムな敵1体に3ターンの【痕跡】を付与する。フィールド上に存在する味方1体につき、自身の行動回数+1、被ダメージが30%ダウンする。

### スペル

**死神のキス・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**死神のキス・ランク2**：単体攻撃。220%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**家族の名において・ランク1**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが20%アップする。

**家族の名において・ランク2**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが30%アップする。

### アルティメット

**生殺与奪の権利**：範囲攻撃。敵全員に150%のリアルダメージを与える。攻撃後、最も残りHPの低い敵に3ターンの【痕跡】状態を付与する。

## スキルセット 5

第1期 EX-4・バトル2・明晰域

### パッシブ

**辣腕家**：バトル開始時、ランダムな敵1体に3ターンの【痕跡】を付与する。フィールド上に存在する味方1体につき、自身の行動回数+1、被ダメージが30%ダウンする。

**形のない夢**：ターン開始時、覚醒フィールド中の場合、味方全員が【形なき者】を1スタック獲得する。

### スペル

**死神のキス・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**死神のキス・ランク2**：単体攻撃。220%のリアルダメージを与える。命中時、対象に3ターンの【痕跡】状態を付与する。

**家族の名において・ランク1**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが20%アップする。

**家族の名において・ランク2**：範囲バフ。味方のMPが2増える。また2ターンの間、味方の与ダメージが30%アップする。

### アルティメット

**生殺与奪の権利**：範囲攻撃。敵全員に150%のリアルダメージを与える。攻撃後、最も残りHPの低い敵に3ターンの【痕跡】状態を付与する。

## 状態

- **生殺予奪**：【陣法】効果：敵の行動後、最大HP×10%分のジェネシスダメージを受ける。
- **痕跡**：付与されている場合、一部攻撃の優先対象となる。
- **形なき者**：攻撃を1回回避する。（効果発生後、1スタック減少）
- **陣法**：バトルフィールドの効果。フィールド上のキャラに持続的な影響を与える。（敵味方双方の陣法は最大1つまで同時存在可能）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Legers the Dead | 死人莱格斯 | 死人萊格斯 | 死者レジャース | 데드맨 레거스 |
