---
title: "葛天（ボス）"
description: "葛天（ボス）は残響の島に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Getian (Boss)"
  - "葛天（首領）"
  - "葛天（首领）"
  - "갈천 (보스)"
  - "Getian"
  - "葛天"
  - "갈천"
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
| 木魅山鬼 SP-1 | 残響の島 | 洞察3 Lv.45 | 285,600 |

## 紹介

> 神出鬼没な羽人。
>
> 彼は鳥や万年の木とともに世界中の骨を読み切った。ただそれだけだった。

## スキル

### パッシブ

**人相占い**：ターン開始時、ランダムな敵1体に【見抜き】状態を付与する

**完全な把握**：ランク2/3以外のスペルの攻撃を受けた後、自身のMP+1、攻撃者に【見抜き】を付与する。

**高慢の威圧**：行動回数+2。ランク2/3以外のスペルの攻撃を受けた時、ダメージ軽減+30%。

**即時返上**：ランク2/3以外のスペルの攻撃を受けた時、自身のMPが5である場合、直接アルティメットを発動する。

**閃光攻撃**：追加行動時、与ダメージが30%アップする。

### スペル

**骨の遺志・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。1体以上の対象が【見抜き】状態である場合、追加で30%のリアルダメージを与える。

**骨の遺志・ランク2**：範囲攻撃。敵2体に140%のリアルダメージを与える。1体以上の対象が【見抜き】状態である場合、追加で30%のリアルダメージを与える。

**かつての笛音・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。1体以上の対象が【見抜き】状態である場合、追加でランク1スペル・骨の遺志で1回追撃する。

**かつての笛音・ランク2**：範囲攻撃。敵2体に140%のリアルダメージを与える。1体以上の対象が【見抜き】状態である場合、追加でランク1スペル・骨の遺志で1回追撃する。

### アルティメット

**枝先の詰問**：範囲攻撃。敵全員に350%のリアルダメージを与える。命中時、対象に【見抜き】状態を付与する。

## 状態

- **見抜き**：デバフマーク。自らスペルを使用すると解除する。未解除の場合、特定の攻撃を受けると、追加効果が発生する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Getian | 葛天 | 葛天 | 葛天 | 갈천 |
