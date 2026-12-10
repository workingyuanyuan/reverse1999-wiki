---
title: "ロード・煤塵カーバンクル"
description: "ロード・煤塵カーバンクルは残響の島に登場する獣本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Ash Lordbuncle"
  - "煤灰卡邦克魯之主"
  - "煤灰卡邦克鲁之主"
  - "석탄재 카벙클의 왕"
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
| ダメージタイプ | メンタル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 骨炭の狼煙 10 | 残響の島 | 洞察3 Lv.40 | 403,056 |

## 紹介

> 煙突を冠とする魔精の領主。
>
> 魔精の領主として、最も重要な「公務」は、心に適う高煙突を選ぶことだ。近年は真っ直ぐに伸びた高煙突がますます林立するようになったため、領主様も繁忙な毎日を送っている。

## スキル

### パッシブ

**阻害無効**：【行動阻害】の影響を受けない。

**順番検査**：攻撃後、対象を3つ後ろの位置に移動させる。対象に付与されているマイナス効果1種類につき、与えるジェネシスダメージが5%アップする。対象に付与されているプラス効果1種類につき、与えるジェネシスダメージが5%ダウンする。

**5日働いて1日休み**：5回行動すると、1ターンの休憩状態になる。休憩中、被ダメージが100%ダウンする。

### スペル

**「良い煙突」展示会・ランク1**：単体攻撃。挑発状態を無視し、1番目の敵に1%のメンタルダメージを与え、さらに対象の最大HP×100%のジェネシスダメージを与える。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Ash Lordbuncle | 煤灰卡邦克鲁之主 | 煤灰卡邦克魯之主 | ロード・煤塵カーバンクル | 석탄재 카벙클의 왕 |
