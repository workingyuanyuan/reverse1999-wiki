---
title: "注意深い門番"
description: "注意深い門番は残響の島に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Cautious Gate Guard"
  - "謹慎的城門郎"
  - "谨慎的城门郎"
  - "신중한 성 문지기"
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
| 木魅山鬼 3 | 残響の島 | 洞察3 Lv.1 | 168,974 |

## 紹介

> 職務に忠実な門番。
>
> 黄銅と鉄でできた良き錠前。お世辞や賄賂で開くことはない。自由に行き来できるのは風だけだ。

## スキル

### パッシブ

**気骨稜稜**：攻撃を受けると、【威風】を1スタック獲得する。行動後、【威風】が4スタック以上の場合、【威風】の全スタックを消費し、1回追撃する。

**馬の調教師Ⅰ**：行動後、赤いしっぽの縞模様の馬を1体召喚する（1ターンにつき最大1回まで発動）。自身に【中毒】が3つ以上ある場合、召喚できなくなる。

**戍守**：ターン開始時、【頑強Ⅱ】を2スタック獲得する。自身に付与されている【行動阻害】が解除された時、2ターンの【阻害無効】を獲得する。

### スペル

**武力排除・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に【謹慎】状態を付与する。攻撃前、対象がすでに【謹慎】状態になった場合、追加で40%のリアルダメージを与え、【謹慎】状態を解除する。

**武力排除・ランク2**：単体攻撃。210%のリアルダメージを与える。命中時、対象に【謹慎】状態を付与する。攻撃前、対象がすでに【謹慎】状態になった場合、追加で60%のリアルダメージを与え、【謹慎】状態を解除する。

**屈服しない・ランク1**：自己カウンター。2ターンの【挑発】状態になる。2ターンの間、自身のリアル防御力が25%アップする。

**屈服しない・ランク2**：自己カウンター。2ターンの【挑発】状態になる。3ターンの間、自身のリアル防御力が35%アップする。

### アルティメット

**破竹の勢いで**：範囲攻撃。敵全員に300%のリアルダメージを与える。2ターンの間、味方全員の与ダメージが30%アップする。

## 状態

- **威風**：バフマーク。一部スペルの効果が強化される。
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **頑強Ⅱ**：攻撃を受けた時、ダメージ軽減+50%。（効果発生後、1スタック減少、解除不可）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害無効**：【行動阻害】の影響を受けない。（解除不可）
- **謹慎**：デバフマーク。特定の攻撃を受けると、追加効果が発生する。
- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Cautious Gate Guard | 谨慎的城门郎 | 謹慎的城門郎 | 注意深い門番 | 신중한 성 문지기 |
