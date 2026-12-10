---
title: "雪山のロード・カーバンクル"
description: "雪山のロード・カーバンクルは深眠域に登場するボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "雪山のロード・カーバンクルのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Snowhill Lordbuncle"
  - "雪山卡邦克魯之主"
  - "雪山卡邦克鲁之主"
  - "설산 카벙클의 왕"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk.json, weekwalk_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 獣、木、岩 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第49期 EX-7・バトル1 | 深眠域 | 獣 | 洞察3 Lv.45 | 441,063 | 1 |
| 第57期 EX-7・バトル1 | 深眠域 | 木 | 洞察3 Lv.45 | 441,063 | 2 |
| 第63期 EX-7・バトル1 | 深眠域 | 岩 | 洞察3 Lv.45 | 501,063 | — |

## 紹介

> 寒さを楽しむ魔精の領主。
>
> 車輪で草原や雪原で絵柄を描くのが好き。そのために、十数以上の「絵筆」を集めている。

## スキルセット 1

第49期 EX-7・バトル1・深眠域

### パッシブ

**暖かな冬毛**：バトル開始時、【暖かな冬毛】を15スタック獲得する。暖かな冬毛をすべて失うと、2ターンの【凍土の寒さ】状態になる。【凍土の寒さ】が消えると、【暖かな冬毛】を15スタック獲得する。

**凍てつく抱擁**：バトル開始時及びターン終了時、【寒流】を1スタック獲得する。

**連続行動Ⅰ**：行動回数+1。

### スペル

**プレイマインドセット・ランク1**：単体攻撃。250%のメンタルダメージを与える。

**ゴールデンムード・ランク1**：範囲攻撃。敵2体に180%のメンタルダメージを与える。

### アルティメット

**所有物と表現方法**：範囲攻撃。敵全員に300%のメンタルダメージを与え、メインターゲットに1ターンの【氷結】状態を付与する。

## スキルセット 2

第57期 EX-7・バトル1・深眠域

### パッシブ

**暖かな冬毛**：バトル開始時、【暖かな冬毛】を15スタック獲得する。暖かな冬毛をすべて失うと、2ターンの【凍土の寒さ】状態になる。【凍土の寒さ】が消えると、【暖かな冬毛】を15スタック獲得する。

**凍てつく抱擁**：バトル開始時及びターン終了時、【寒流】を1スタック獲得する。

**連続行動Ⅰ**：行動回数+1。

### スペル

**プレイマインドセット・ランク1**：単体攻撃。250%のメンタルダメージを与える。

**ゴールデンムード・ランク1**：範囲攻撃。敵2体に180%のメンタルダメージを与える。

### アルティメット

**所有物と表現方法**：範囲攻撃。敵全員に300%のメンタルダメージを与え、メインターゲットに1ターンの【氷結】状態を付与する。

## 状態

- **暖かな冬毛**：【氷結】を無効化する。攻撃を受けた時、ダメージ軽減+80%。（効果発生後、1スタック減少、解除不可）
- **凍土の寒さ**：行動不能。クリティカル耐性率-30%、ダメージ軽減-30%。
- **寒流**：攻撃後、メインターゲットに【コールド】を1スタック付与する。
- **氷結**：行動不能。メンタルダメージを受けると解除される。
- **コールド**：2回までスタックすると、氷結効果に変わる。氷結がすでに存在する場合はその効果の持続ターン+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Snowhill Lordbuncle | 雪山卡邦克鲁之主 | 雪山卡邦克魯之主 | 雪山のロード・カーバンクル | 설산 카벙클의 왕 |
