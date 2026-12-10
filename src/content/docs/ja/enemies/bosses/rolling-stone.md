---
title: "ロックンロールの魂"
description: "ロックンロールの魂は残響の島に登場する岩本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Rolling Stone"
  - "搖滾孤魂"
  - "摇滚孤魂"
  - "로큰롤 고스트"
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
| ダメージタイプ | メンタル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 星体の悪兆 8 | 残響の島 | 洞察3 Lv.30 | 305,524 |

## 紹介

> いつまでも自由自在、どこまでも時代の波をけたている。全ての星があなたに注目している。恥ずかしがる必要はない！レッツ、ロックンロール！

## スキル

### パッシブ

**ブランニュー・ソング**：当該ターン中に自らスペルを使用しなかった場合、ターン終了時、【ビーティングハート】状態になる。

**ロックは決して死なない**：アルティメットの発動後、全てのポータブルスピーカーを回収する。

**トリオ**：ターン終了時、HPが80%/60%/40%/20%以下の場合、順次に3つのポータブルスピーカーを召喚する。（各段階で最大1回まで発動）

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**ウォッシュ・ユア・イヤー・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ウォッシュ・ユア・イヤー・ランク2**：単体攻撃。300%のメンタルダメージを与える。

**クリーン・ユア・アイ・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**クリーン・ユア・アイ・ランク2**：範囲攻撃。敵2体に175%のメンタルダメージを与える。またこの攻撃でクリティカルが発生すると、対象のMPを1減らす。

### アルティメット

**フェスと眠らない夜**：範囲攻撃。敵全員に300%のメンタルダメージを与える。

## 状態

- **ビーティングハート**：クリティカル率+50%。クリティカル率の上限を超えた分はクリティカルダメージに変換される。クリティカルが発生すると消える。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Rolling Stone | 摇滚孤魂 | 搖滾孤魂 | ロックンロールの魂 | 로큰롤 고스트 |
