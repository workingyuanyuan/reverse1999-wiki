---
title: "アクション俳優"
description: "アクション俳優は深眠域に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Martial Arts Actor"
  - "武打演員"
  - "武打演员"
  - "액션 배우"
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
| 第61期 EX-5・バトル1 | 深眠域 | 洞察3 Lv.10 | 68,983 |

## スキル

### パッシブ

**武術の基本**：スキルを発動するたびに、【武術の型】を2スタック獲得する。攻撃時、【武術の型】が4スタック以上ある場合、発動したスキルは【武術の型】を3スタック解除し、強化される。

### スペル

**決めポーズ・ランク1**：単体攻撃。200%のリアルダメージを与え、対象に【脆弱】を1スタック付与する。強化状態中の場合、追加で80%のリアルダメージを与え、さらに【脆弱】を1スタック付与する。

**決めポーズ・ランク2**：単体攻撃。300%のリアルダメージを与え、対象に【脆弱】を1スタック付与する。強化状態中の場合、追加で80%のリアルダメージを与え、さらに【脆弱】を1スタック付与する。

**独自の技・ランク1**：単体攻撃。200%のリアルダメージを与える。強化状態中の場合、追加で100%のリアルダメージを与える。

**独自の技・ランク2**：単体攻撃。300%のリアルダメージを与える。強化状態中の場合、追加で100%のリアルダメージを与える。

### アルティメット

**多才多芸**：単体攻撃。500%のリアルダメージを与え、自身のMP+1。強化状態中の場合、さらにMP+2。

## 状態

- **武術の型**：一定スタックになると、バフを消費し、次の神秘術を強化する。
- **脆弱**：攻撃を受けた時、ダメージ軽減-50%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Martial Arts Actor | 武打演员 | 武打演員 | アクション俳優 | 액션 배우 |
