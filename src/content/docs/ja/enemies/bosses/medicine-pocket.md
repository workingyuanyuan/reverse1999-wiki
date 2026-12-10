---
title: "メディスンポケット（ボス）"
description: "メディスンポケット（ボス）は深眠域に登場する岩本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Medicine Pocket (Boss)"
  - "兔毛手袋（首領）"
  - "兔毛手袋（首领）"
  - "메디슨 포켓 (보스)"
  - "Medicine Pocket"
  - "兔毛手袋"
  - "メディスンポケット"
  - "메디슨 포켓"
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
| 本源 | 岩 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第54期 EX-5・バトル1 | 深眠域 | 洞察3 Lv.10 | 58,441 |

## 紹介

> 初期コスチューム

## スキル

### パッシブ

**森の鈴**：アルティメットの発動後、味方全員がメディスンポケットの攻撃力×80%のHPを回復する。

**限界量の薬品**：撃破されると、攻撃者のMPとひらめきを0にする。

**森の鈴**：アルティメットの発動後、味方全員が危険なお医者さんの攻撃力×80%のHPを回復する。

### スペル

**固有慣習・ランク1**：単体攻撃。150%のメンタルダメージを与える。命中時、1ターンの間、対象の被ダメージを20%アップさせる。

**固有慣習・ランク2**：単体攻撃。250%のメンタルダメージを与える。命中すると、1ターンの間、対象の被ダメージを20%アップさせる。

**固有慣習・ランク3**：単体攻撃。450%のメンタルダメージを与える。命中すると、1ターンの間、対象の被ダメージを20%アップさせる。

**錬金容器・ランク1**：範囲回復。味方全員のHPを発動者の攻撃力×80%分回復する。さらに追加で【強固】を1スタック付与する。

**錬金容器・ランク2**：範囲回復。味方全員のHPを発動者の攻撃力×120%分回復する。さらに追加で【強固】を1スタック付与する。

**錬金容器・ランク3**：範囲回復。味方全員のHPを発動者の攻撃力×200%分回復する。さらに追加で【強固】を1スタック付与する。

### アルティメット

**２６の副反応**：単体攻撃。450%のメンタルダメージを与え、自身のMPが1増える。命中時、対象に1ターンの【気絶】状態を付与する。

## 状態

- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Medicine Pocket | 兔毛手袋 | 兔毛手袋 | メディスンポケット | 메디슨 포켓 |
