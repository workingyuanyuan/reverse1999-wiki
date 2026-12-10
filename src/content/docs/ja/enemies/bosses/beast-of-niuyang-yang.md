---
title: "杻陽の獣・陽"
description: "杻陽の獣・陽は残響の島に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Beast of Niuyang · Yang"
  - "杻陽之獸·陽"
  - "杻阳之兽·阳"
  - "축양의 야수·양"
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
| 木魅山鬼 10 | 残響の島 | 洞察3 Lv.40 | 308,337 |

## 紹介

> 神話に登場する獣に近い造物。
>
> 何万年もの間、人々は火の明かりと煙の中から火種を手に入れ、杻陽の獣のための祠を建てた。

## スキル

### パッシブ

**自動反撃Ⅱ**：ダメージ軽減が40%アップし、受けるジェネシスダメージが40%アップする。メインターゲットとしてランク1/2スペルの攻撃を受けると、ランク1【炎を踏んで立ち去る】で反撃する。

**身を焼く烈火**：ランク1/2/3スペルの攻撃を受けると、自身が2/1/0MPを獲得し、攻撃者が0/1/2MPを獲得する。

**活性関節**：攻撃時、ダメージボーナスが30%アップする。自身に【中毒】が3つ以上ある場合、攻撃時、ダメージボーナスが60%ダウンする。

### スペル

**炎を踏んで立ち去る・ランク1**：単体攻撃。180%のリアルダメージを与える。対象が【灼熱】状態の場合、対象に1ターンの【武装解除】状態を付与する。

**炎を踏んで立ち去る・ランク2**：単体攻撃。210%のリアルダメージを与える。対象が【灼熱】状態の場合、対象に1ターンの【武装解除】状態を付与する。

**消えないウェーク炎・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象が【灼熱】状態の場合、対象に【脆弱】を1スタック付与する。

**消えないウェーク炎・ランク2**：範囲攻撃。敵2体に140%のリアルダメージを与える。対象が【灼熱】状態の場合、対象に【脆弱】を1スタック付与する。

### アルティメット

**世に燃え盛る火種**：範囲攻撃。敵全員に300%のリアルダメージを与える。命中時、対象に【灼熱】を2スタック付与する。

## 状態

- **炎を踏んで立ち去る**：単体攻撃。180%のリアルダメージを与える。対象が【灼熱】状態の場合、対象に1ターンの【武装解除】状態を付与する。
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **灼熱**：攻撃力+5%、ターン終了時、自身最大HP×8%分のジェネシスダメージを受ける。（スタック可能、杻陽獣・陰にスペルを使用すると解除する）
- **武装解除**：アタック系スペルが使用できない。
- **脆弱**：攻撃を受けた時、ダメージ軽減-50%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Beast of Niuyang · Yang | 杻阳之兽·阳 | 杻陽之獸·陽 | 杻陽の獣・陽 | 축양의 야수·양 |
