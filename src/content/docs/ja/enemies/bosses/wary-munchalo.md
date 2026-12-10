---
title: "警戒するノロリン"
description: "警戒するノロリンは残響の島に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Wary Munchalo"
  - "警戒的慢慢吞"
  - "경계의 식사"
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
| 本源 | 星 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 木魅山鬼 SP-2 | 残響の島 | 洞察3 Lv.50 | 391,432 |

## 紹介

> ずっと何かを噛んでいる魔精。
>
> 優れた食欲と独特な消化能力によって、魔精社で終身契約を得た。

## スキル

### パッシブ

**大食い**：すべての【ステータス低下】を無効化する。毎回行動後、【大きくなる】を2スタック獲得する。ターン終了時、敵全員がノロリンの最大HP×0.5%分のHPを失う。

**痛みを食欲に**：バトル開始時及び2ターンの終了ごとに、【警戒】状態になる。攻撃を受けた時、【警戒】状態中の場合、【大きくなる】を1スタック獲得する。

### スペル

**丈夫な歯・ランク1**：自己回復。攻撃力×200%分のHPを回復する。

**断熱層・ランク1**：自己バフ。【強固】を3スタック獲得する。

### アルティメット

**ずっと食べている**：自己回復。失ったHPの20%を回復し、【大きくなる】を10スタック獲得する。

## 状態

- **大きくなる**：最大HPが1%アップする。（スタック可能）
- **警戒**：被ダメージが30%ダウンし、攻撃を受けると、MP+1。
- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Wary Munchalo | 警戒的慢慢吞 | 警戒的慢慢吞 | 警戒するノロリン | 경계의 식사 |
