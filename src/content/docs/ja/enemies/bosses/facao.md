---
title: "法曹"
description: "法曹は残響の島に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Facao"
  - "법조"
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
  - title: "Reverse: 1999 Wiki (Fandom)、Facao (Enemy)、版 19016"
    url: https://reverse1999.fandom.com/wiki/Facao_(Enemy)?oldid=19016
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 星 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 木魅山鬼 5 | 残響の島 | 洞察3 Lv.10 | 202,297 |

## 紹介

> 沛県で刑法の審判を担当する判官。
>
> 百姓の心の中にある天秤。正義を振りかざす剣以外に、手にするものはない。

## スキル

### パッシブ

**恩威並行**：自ら攻撃する、または攻撃を受けると、【威風】を1スタック獲得する。自ら攻撃した後、【威風】が4スタック以上の場合、【威風】の全スタックを消費し、1回追撃する。

**鉄面**：失った最大HPの10%につき、ダメージ軽減が5%アップする。

当該ターン中に自ら行動しなかった場合、ターン終了時、自身の最大HPの25%分のHPを回復し、【激昂】を2スタック獲得する（最大4回まで発動）。

### スペル

**懲悪の道・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に【謹慎】状態を付与する。攻撃前、対象がすでに【謹慎】状態になった場合、追加で40%のリアルダメージを与え、【謹慎】状態を解除する。

**懲悪の道・ランク2**：単体攻撃。210%のリアルダメージを与える。命中時、対象に【謹慎】状態を付与する。攻撃前、対象がすでに【謹慎】状態になった場合、追加で60%のリアルダメージを与え、【謹慎】状態を解除する。

**許すまじ・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、2ターンの間、対象のリアル防御力が20%ダウンする。

**許すまじ・ランク2**：範囲攻撃。敵2体に140%のリアルダメージを与える。命中時、2ターンの間、対象のリアル防御力が20%ダウンする。

### アルティメット

**百姓と道義の中**：範囲攻撃。敵全員に320%のリアルダメージを与る。自身が【激昂】を1スタック獲得する。

## 状態

- **威風**：バフマーク。一部スペルの効果が強化される。
- **激昂**：攻撃する時、ダメージボーナス+50%。（発動すると1スタック減少）
- **謹慎**：デバフマーク。特定の攻撃を受けると、追加効果が発生する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Facao | 法曹 | 法曹 | 法曹 | 법조 |
