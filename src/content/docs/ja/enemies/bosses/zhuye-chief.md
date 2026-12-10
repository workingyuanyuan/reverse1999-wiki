---
title: "燭夜の頭領"
description: "燭夜の頭領は残響の島と深眠域に登場する星本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "燭夜の頭領のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Zhuye Chief"
  - "燭夜魁首"
  - "烛夜魁首"
  - "촉야 대장"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerConfig.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerEpisodeMo.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 星 |
| ダメージタイプ | メンタル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/)、[深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 木魅山鬼 8 | 残響の島 | 洞察3 Lv.30 | 185,791 | 1 |
| 第53期 EX-6・バトル2 | 深眠域 | 洞察3 Lv.20 | 82,421 | 2 |
| 第55期 EX-5・バトル2 | 深眠域 | 洞察3 Lv.10 | 52,822 | 2 |

## 紹介

> 酒屋の悪夢。行った先々は酒の一滴も残らない。
>
> 最高級の芳醇な美酒以外は酔うこともない。

## スキルセット 1

木魅山鬼 8・残響の島

### パッシブ

**軽蔑Ⅲ**：ランク1スペルの攻撃を受けた時、自身のMP+5、2ターンの【MPガード】状態になる。

**精強剛健**：行動後、【沈積】を3スタック獲得する。9スタックになると、【瞬間火力】を獲得する。ランク2/3スペルの攻撃を受けた時、【沈積】を2/3スタック失う。当該ターン中に行動しなかった場合、【沈積】をすべて失う。

### スペル

**落下の翼・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。1体以上の対象が【中毒】状態の場合、追加で30%のメンタルダメージを与える。

**落下の翼・ランク2**：範囲攻撃。敵2体に140%のメンタルダメージを与える。1体以上の対象が【中毒】状態の場合、追加で30%のメンタルダメージを与える。

**突き破りの長鳴・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。1体以上の対象が【中毒】状態の場合、ランク1スペル・落下の翼で1回追撃する。

**突き破りの長鳴・ランク2**：範囲攻撃。敵2体に140%のメンタルダメージを与える。1体以上の対象が【中毒】状態の場合、ランク1スペル・落下の翼で1回追撃する。

### アルティメット

**羽、羽、羽！**：範囲攻撃。敵全員に300%のメンタルダメージを与える。攻撃後、フィールド上の全員の【中毒】効果を即座に発動させる。

## スキルセット 2

第53期 EX-6・バトル2・深眠域、第55期 EX-5・バトル2・深眠域

### スペル

**落下の翼・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。1体以上の対象が【中毒】状態の場合、追加で30%のメンタルダメージを与える。

**落下の翼・ランク2**：範囲攻撃。敵2体に140%のメンタルダメージを与える。1体以上の対象が【中毒】状態の場合、追加で30%のメンタルダメージを与える。

**突き破りの長鳴・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。1体以上の対象が【中毒】状態の場合、ランク1スペル・落下の翼で1回追撃する。

**突き破りの長鳴・ランク2**：範囲攻撃。敵2体に140%のメンタルダメージを与える。1体以上の対象が【中毒】状態の場合、ランク1スペル・落下の翼で1回追撃する。

### アルティメット

**羽、羽、羽！**：範囲攻撃。敵全員に300%のメンタルダメージを与える。攻撃後、フィールド上の全員の【中毒】効果を即座に発動させる。

## 状態

- **MPガード**：MPが減少しなくなる。
- **沈積**：9スタックになると、【瞬間火力】に変化し、ダメージが大幅に強化される。
- **瞬間火力**：貫通率、クリティカル率が50%アップし、【行動阻害】の影響を受けない。（解除不可）
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Zhuye Chief | 烛夜魁首 | 燭夜魁首 | 燭夜の頭領 | 촉야 대장 |
