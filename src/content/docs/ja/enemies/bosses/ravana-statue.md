---
title: "ラーヴァナ像"
description: "ラーヴァナ像は残響の島に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Ravana Statue"
  - "羅波那像"
  - "罗波那像"
  - "라바나상"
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
  - title: "Reverse: 1999 Wiki (Fandom)、Ravana Statue (Enemy)、版 109680"
    url: https://reverse1999.fandom.com/wiki/Ravana_Statue_(Enemy)?oldid=109680
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 星体の悪兆 5 | 残響の島 | 洞察3 Lv.10 | 125,874 |

## 紹介

> 操られた羅刹像。虚偽と真実の境界線を飛び越えている。
>
> 暴虐と哀号をもたらし、悔いることを知らず。

## スキル

### パッシブ

**土崩瓦解**：バトル開始時、最大HP×30%分の【金剛の加護】を獲得する（最大1回まで発動）。【金剛の加護】を失うと、2ターンの【割れ物】状態になる。

**連続行動Ⅰ**：行動回数+1。

**衛星**：バトル開始時、【衛星】を15スタック獲得する。攻撃を受けるたびに、1スタック減少する。

### スペル

**招災・ランク1**：単体攻撃。160%のリアルダメージを与える。命中時、1ターンの間、対象の与ダメージを15%ダウンさせる。

**悪念・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、1ターンの間、対象のクリティカルダメージを30%ダウンさせる。

### アルティメット

**世界は一度滅びよ**：範囲攻撃。敵全員に300%のリアルダメージを与える。自身の再生率が30%アップし、シールドを失うと無効になる。自身に【シールド】効果がない場合、3ターンの間、自身の最大HP×30%分の【金剛の加護】を獲得する。

## 状態

- **金剛の加護**：シールド。クリティカル防御力+20%、ダメージ軽減+20%。割れ物状態にならない。
- **割れ物**：ダメージ軽減-30%、クリティカル防御力-30%。
- **衛星**：ダメージ軽減+70%。（攻撃を受けると、1スタック減少）
- **シールド**：効果が持続している間、一定ダメージを防ぐ。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Ravana Statue | 罗波那像 | 羅波那像 | ラーヴァナ像 | 라바나상 |
