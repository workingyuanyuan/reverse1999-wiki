---
title: "繭の中のもの"
description: "繭の中のものは深眠域に登場する獣と木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "繭の中のもののスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Cocooned Being"
  - "繭中物"
  - "茧中物"
  - "고치 속 존재"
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
| 第43期 EX-7・バトル1 | 深眠域 | 獣 | 洞察3 Lv.45 | 154,210 | 1 |
| 第43期 EX-7・バトル1 | 深眠域 | 獣 | 洞察3 Lv.45 | 154,210 | 2 |
| 第50期 EX-7・バトル2 | 深眠域 | 獣 | 洞察3 Lv.45 | 224,210 | 1 |
| 第50期 EX-7・バトル2 | 深眠域 | 獣 | 洞察3 Lv.45 | 224,210 | 2 |
| 第62期 EX-7・バトル2 | 深眠域 | 木 | 洞察3 Lv.45 | 334,210 | — |

## 紹介

> 漆黒の海風に包まれて生まれた繭。
>
> 弱々しい胎衣は黒と青の絹糸で織り上げられている。その中で鼓動しているものは、太陽さえも呑み込むほどの力を持っている。そして、すべてが日没のように消え去る頃、それは紅炎の中で羽化した。

## スキルセット 1

第43期 EX-7・バトル1・深眠域、第50期 EX-7・バトル2・深眠域

### パッシブ

**蛹室**：バトル開始時及びターン開始時、フィールド上にまたはサブメンバーとしている味方1体につき、1ターンの間、自身のダメージ軽減が5%アップする。（最大5スタック）

**鱗粉の排列Ⅰ**：Phase 2になると、毎ターン終了時、自身が【脱皮】状態ではない場合、ランダムなマヌス・ヴェンデッタのメンバー2体を味方のサブメンバーとして召喚する。任意の味方の離脱後、【脱皮】のチャネル状態の持続ターン数+1。

### スペル

**飛散・ランク1**：範囲攻撃。敵2体に100%のメンタルダメージを与え、追加で自身の攻撃力×50%分のジェネシスダメージを与える。

**飛散・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与え、追加で自身の攻撃力×50%分のジェネシスダメージを与える。

**惑乱・ランク1**：範囲バフ。2ターンの間、味方全員の被ダメージが15%ダウンする。フィールド上に味方がいない場合、ヌクタイオ人を1体召喚する。フィールド上に味方がいる場合、サブメンバーとして召喚する。

**惑乱・ランク2**：範囲バフ。2ターンの間、味方全員の被ダメージが20%ダウンする。フィールド上に味方がいない場合、ヌクタイオ人を1体召喚する。フィールド上に味方がいる場合、サブメンバーとして召喚する。

### アルティメット

**繭の裂け目より**：範囲攻撃。敵2体に300%のメンタルダメージを与える。命中時、対象に1ターンの【混乱】状態を付与する。

## スキルセット 2

第43期 EX-7・バトル1・深眠域、第50期 EX-7・バトル2・深眠域

### パッシブ

**蛹室**：バトル開始時及びターン開始時、フィールド上にまたはサブメンバーとしている味方1体につき、1ターンの間、自身のダメージ軽減が5%アップする。（最大5スタック）

**鱗粉の排列Ⅰ**：Phase 2になると、毎ターン終了時、自身が【脱皮】状態ではない場合、マヌス・ヴェンデッタのメンバー2体を味方のサブメンバーとして召喚する。任意の味方の離脱後、【脱皮】のチャネル状態の持続ターン数+1。

### スペル

**噴き出し・ランク1**：単体攻撃。4番目の敵に200%のメンタルダメージを与える。対象に【混乱】状態がある場合、追加で対象の最大HP×10%分のジェネシスダメージを与える。

**噴き出し・ランク2**：単体攻撃。4番目の敵に250%のメンタルダメージを与える。対象に【混乱】状態がある場合、追加で対象の最大HP×10%分のジェネシスダメージを与える。

**振り払い・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。自身が【脱皮】状態ではない場合、MP+1。

**振り払い・ランク2**：範囲攻撃。敵2体に200%のメンタルダメージを与える。自身が【脱皮】状態ではない場合、MP+1。

### アルティメット

**海風の葬式Ⅰ**：自己チャネル。自身が【脱皮】のチャネル状態である場合、【脱皮】状態が終了し、即座に【色無き闇に孕む起源】を発動する。その後、3ターンの【脱皮】状態になる。

自身が【脱皮】のチャネル状態ではない場合、1ターンの【脱皮】状態になる。

## 状態

- **脱皮**：3ターンのチャネル状態に入る。終了後、敵全員に【色無き闇に孕む起源】を発動する。
- **混乱**：3回スタックすると、2ターンの【ダメージボーナス低下Ⅰ】になる。
- **色無き闇に孕む起源**：範囲攻撃。フィールド上の味方全員が残りHPの50%を失い、敵全員に300%のメンタルダメージを与え、さらに3番目、4番目の敵に2ターンの【混乱】状態を付与する。

  フィールド上に味方がいない場合、追加で1番目、2番目の敵に2ターンの【混乱】状態を付与する。
- **ダメージボーナス低下Ⅰ**：ダメージボーナス-40%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Cocooned Being | 茧中物 | 繭中物 | 繭の中のもの | 고치 속 존재 |
