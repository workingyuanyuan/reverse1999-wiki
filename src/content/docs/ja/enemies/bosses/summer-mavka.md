---
title: "マフカ・夏"
description: "マフカ・夏は残響の島に登場する獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Summer · Mavka"
  - "夏·露薩爾姬"
  - "夏·露萨尔姬"
  - "여름·루살키"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerConfig.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerEpisodeMo.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 獣 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 原始の歓楽 SP-1 | 残響の島 | 洞察3 Lv.50 | 313,146 |

## 紹介

> 獣の本源の魔精。全身びしょ濡れの女性。
>
> 彼女は自分が認めた全ての子どもを胸に抱く。あなたや私を含めて。

## スキル

### パッシブ

**春夏秋冬**：バトル開始時、4ターンの陣法【春夏秋冬】を配置する。5ターンごとに、陣法【春夏秋冬】がない場合、4ターンの陣法【春夏秋冬】を再度配置する。

**夏の成長**：ターン終了時、味方全員のMP+1。陣法【春夏秋冬】持続中の場合、追加でMP+1。

### スペル

**悲怨・獣・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

**懲戒・獣・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

### アルティメット

**失われた舞い・獣**：範囲攻撃。敵全員に250%のリアルダメージを与える。命中時、対象のMPを1吸収する。

## 状態

- **春夏秋冬**：陣法：再生率+20%、攻撃力+10%、貫通率+20%、クリティカルダメージ+30%。ターン終了時、\[四季の移り変わり\]を1スタック獲得する。ターン開始時、\[四季の移り変わり\]が4スタック以上の場合、全スタックを消費し、アルティメットを発動する。
- **四季の移り変わり**：4スタックになると、ターン開始時、アルティメットを発動する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Summer · Mavka | 夏·露萨尔姬 | 夏·露薩爾姬 | マフカ・夏 | 여름·루살키 |
