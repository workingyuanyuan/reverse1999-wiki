---
title: "星体観測機"
description: "星体観測機は残響の島に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Stellar Probe"
  - "星體勘測器"
  - "星体勘测器"
  - "천체 탐사기"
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
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 星体の悪兆 3 | 残響の島 | 洞察3 Lv.1 | 104,321 |

## スキル

### パッシブ

**宇宙速度**：ターン終了時、自身に【シールド】または【カウンター】状態がある場合、1ターンの【宇宙速度】を獲得する。

### スペル

**捕獲されし者・ランク1**：単体攻撃。160%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で60%のリアルダメージを与える。

**捕獲されし者・ランク2**：単体攻撃。240%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で90%のリアルダメージを与える。

**悪意なき者・ランク1**：自己カウンター。1ターンの間、【挑発】状態になり、被ダメージが40%ダウンする。

**悪意なき者・ランク2**：自己カウンター。2ターンの間、【挑発】状態になり、被ダメージが40%ダウンする。

### アルティメット

**近未来星間戦争・序**：範囲攻撃。敵全員に200%のリアルダメージを与える。命中時、対象に1ターンの【武装解除】と【沈黙】状態を付与する。

## 状態

- **シールド**：効果が持続している間、一定ダメージを防ぐ。
- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **宇宙速度**：被ダメージが30%ダウンするが、被ジェネシスダメージが60%アップする。
- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **武装解除**：アタック系スペルが使用できない。
- **沈黙**：バフ・デバフ・ヒール・カウンター系スペルが使用できない。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Stellar Probe | 星体勘测器 | 星體勘測器 | 星体観測機 | 천체 탐사기 |
