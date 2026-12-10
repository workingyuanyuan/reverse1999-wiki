---
title: "マフカ・春"
description: "マフカ・春は残響の島に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Spring · Mavka"
  - "春·露薩爾姬"
  - "春·露萨尔姬"
  - "봄·루살키"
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
| 本源 | 木 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 原始の歓楽 SP-1 | 残響の島 | 洞察3 Lv.50 | 313,146 |

## 紹介

> 木の本源の魔精。全身びしょ濡れの女性。
>
> 人々がその奇妙な花の香りに気付いた時には、すでに手遅れとなっている。

## スキル

### パッシブ

**春夏秋冬**：バトル開始時、4ターンの陣法【春夏秋冬】を配置する。5ターンごとに、陣法【春夏秋冬】がない場合、4ターンの陣法【春夏秋冬】を再度配置する。

**春の息吹**：攻撃後、対象に3ターンの【中毒】を1個付与し、ターン終了時、発動者の攻撃力×30%分のジェネシスダメージを与える。陣法【春夏秋冬】持続中の場合、追加で1個付与する。

### スペル

**悲怨・木・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時の貫通率が40%アップする。

**懲戒・木・ランク1**：範囲攻撃。敵2体に80%のリアルダメージを与える。命中時、対象に2ターンの【中毒】状態を付与し、毎ターンの終了時に発動者の攻撃力×30%のジェネシスダメージを与える。

### アルティメット

**失われた舞い・木**：範囲攻撃。敵全員に350%のリアルダメージを与える。命中時、対象の【中毒】の残りスタック効果を即座に発動させ、解除する。

## 状態

- **春夏秋冬**：陣法：再生率+20%、攻撃力+10%、貫通率+20%、クリティカルダメージ+30%。ターン終了時、\[四季の移り変わり\]を1スタック獲得する。ターン開始時、\[四季の移り変わり\]が4スタック以上の場合、全スタックを消費し、アルティメットを発動する。
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **四季の移り変わり**：4スタックになると、ターン開始時、アルティメットを発動する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Spring · Mavka | 春·露萨尔姬 | 春·露薩爾姬 | マフカ・春 | 봄·루살키 |
