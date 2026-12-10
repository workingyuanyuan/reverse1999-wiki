---
title: "水棲キキルン"
description: "水棲キキルンは深眠域に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Aquatic Qiqirn"
  - "水棲奇肯恩"
  - "水栖奇肯恩"
  - "수생 키키른"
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
| 本源 | 木 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第53期 EX-7・バトル1 | 深眠域 | 洞察3 Lv.45 | 294,559 |

## 紹介

> 寒冷水域に生息するイヌ科の魔精。
>
> 謙遜は美徳だ。魔精たちはそれを陸に与えた。

## スキル

### パッシブ

**氷原の掩蔽Ⅱ**：リアルダメージ系の攻撃を受けた時、クリティカル防御力が25%アップする。メンタルダメージ系の攻撃を受けた時、クリティカル防御力が25%ダウンする。

攻撃を受けた時、この攻撃でクリティカルが発生しなかった場合、攻撃者に【積雪】を1スタック付与する。

**環境適応**：攻撃を受けると、再生率が10%アップする（最大5回までスタック可）。ターン終了時、本状態を解除する。

### スペル

**しっぽ攻撃・ランク1**：単体攻撃。200%のリアルダメージを与える。

**しっぽ攻撃・ランク2**：単体攻撃。250%のリアルダメージを与える。

**親近の飛びつき・ランク1**：範囲攻撃。120%のリアルダメージを与える。命中時、1回の攻撃の間、対象のクリティカル率を20%ダウンさせる。

**親近の飛びつき・ランク2**：範囲攻撃。150%のリアルダメージを与える。命中時、1回の攻撃の間、対象のクリティカル率を20%ダウンさせる。

### アルティメット

**情熱の追いかけっこ**：単体攻撃。300%のリアルダメージを与える。自身が失ったHPの40%を回復する。

## 状態

- **積雪**：クリティカル耐性率-7.5%、ダメージ軽減+7.5%。5回までスタックすると、氷結状態になる。氷結がすでに存在する場合はその効果の持続ターン+1。（アルティメットの発動時に解除される）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Aquatic Qiqirn | 水栖奇肯恩 | 水棲奇肯恩 | 水棲キキルン | 수생 키키른 |
