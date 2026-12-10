---
title: "アシュラ王像"
description: "アシュラ王像は残響の島に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Asura Statue (King)"
  - "阿修羅王像"
  - "阿修罗王像"
  - "아수라대왕상"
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
| 星体の悪兆 6 | 残響の島 | 洞察3 Lv.15 | 85,476 |

## 紹介

> 石窟の中のアシュラ像――屈強。
>
> 手で陽月を遮り、声は雷鳴がごとし。

## スキル

### パッシブ

**土崩瓦解Ⅲ**：バトル開始時、最大HP×30%分の【誅罰の加護】を獲得する（最大1回まで発動）。【誅罰の加護】を失うと、2ターンの【割れ物】状態になる。

**連続行動Ⅰ**：行動回数+1。

### スペル

**日食・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、1ターンの間、対象のクリティカルダメージを30%ダウンさせる。

**日食・ランク2**：範囲攻撃。敵2体に150%のリアルダメージを与える。命中時、2ターンの間、対象のクリティカルダメージを30%ダウンさせる。

**雷霆・ランク1**：自己カウンター。1ターンの【反射】状態になる。攻撃を受けた時、自身の攻撃力×100%分のジェネシスダメージを反射する。

**雷霆・ランク2**：自己カウンター。自身の【状態異常】を解除し、1ターンの【反射】状態になる。攻撃を受けると、自身の攻撃力×100%のジェネシスダメージを反射する。

### アルティメット

**天地生滅**：範囲攻撃。敵全員に300%のリアルダメージを与える。自身に【シールド】効果がない場合、3ターンの間、自身の最大HP×30%分の【誅罰の加護】を獲得する。

## 状態

- **誅罰の加護**：シールド。クリティカル防御力+20%、ダメージボーナス+20%。割れ物状態にならない。
- **割れ物**：ダメージ軽減-30%、クリティカル防御力-30%。
- **反射**：攻撃を受けると、敵にジェネシスダメージを与える。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Asura Statue (King) | 阿修罗王像 | 阿修羅王像 | アシュラ王像 | 아수라대왕상 |
