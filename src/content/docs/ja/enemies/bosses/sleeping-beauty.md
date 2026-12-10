---
title: "眠り姫"
description: "眠り姫は残響の島に登場する木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Sleeping Beauty"
  - "睡美人"
  - "잠자는 숲속의 공주"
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
| ダメージタイプ | メンタル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 演劇の投影 10 | 残響の島 | 洞察3 Lv.40 | 403,056 |

## 紹介

> 悪夢に憑りつかれ、運命の人に呼び覚まされる瞬間を待っている。

## スキル

### パッシブ

**眠り姫**：バトル開始時、【夢なき夢】を獲得する。自身が【夢なき夢】状態中の場合、毎ターン開始時、ダメージボーナスとダメージ軽減+15%。味方の離脱時、最大HPの25%分のHPを失う。ターン開始時、フィールド上に味方がいない場合、【夢なき夢】を解除する。

**夢のヴェール**：ターン終了時、【夢なき夢】状態ではない、かつ【シールド】がない場合、失ったHP×20%分のシールドを獲得する。【シールド】がなくなると、最大HPの10%分のHPを失う。

**昼夜が巡る**：ターン終了時、フィールド上のキャラ全員が【昼】を獲得する。ターン開始時、フィールド上のキャラ全員が【夜】を獲得する。

**連続行動Ⅰ**：行動回数+1。

### スペル

**旋回のハミング・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、対象に【燃焼】を2スタック付与する。

**旋回のハミング・ランク2**：範囲攻撃。敵2体に150%のリアルダメージを与える。命中時、対象に【燃焼】を2スタック付与する。

**意志の自由・ランク1**：範囲デバフ。2ターンの間、敵全員のクリティカル防御力とリアル防御力を15%ダウンさせる。

**意志の自由・ランク2**：範囲デバフ。2ターンの間、敵全員のクリティカル防御力とリアル防御力を20%ダウンさせる。

### アルティメット

**血に喉が詰まるまで**：対象に【燃焼】を10スタック付与し、対象以外の敵に【燃焼】を5スタック付与し、味方全員に【激昂】を1スタック付与する。追加で【インテルメッツォ】を1回発動し、この攻撃時のスペル威力がメインターゲットの上限数を超えた分の燃焼スタック数×5%分アップする。

## 状態

- **夢なき夢**：行動不可、受ける全てのダメージが1になる。（解除不可）
- **シールド**：効果が持続している間、一定ダメージを防ぐ。
- **昼**：攻撃力-15%、ダメージ軽減-15%。
- **夜**：攻撃力+15%、ダメージ軽減+15%。
- **燃焼**：被回復効果が15%ダウンする（この効果は累積不可）。ターン終了時、所持者の攻撃力×4%分のジェネシスダメージを受ける。（最大30スタック。複数の燃焼は1つの【状態異常】と見なされ、効果発生後、スタック数が半分差し引かれる）
- **激昂**：攻撃する時、ダメージボーナス+50%。（発動すると1スタック減少）
- **インテルメッツォ**：敵全員に50%のリアルダメージを与える。対象が【燃焼】状態の場合、【燃焼】状態1スタックにつき、追加で10%のリアルダメージを与える。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Sleeping Beauty | 睡美人 | 睡美人 | 眠り姫 | 잠자는 숲속의 공주 |
