---
title: "会場の救急隊員"
description: "会場の救急隊員は深眠域に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Sports Physician"
  - "場邊急救員"
  - "场边急救员"
  - "장외 구급대원"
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
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第56期 EX-7・バトル1 | 深眠域 | 洞察3 Lv.45 | 381,194 |

## 紹介

> 選手に応急処置を施す医者。
>
> 試合のルールが長くなっていくのにつれて、このワーカホリックなドクターは、応急処置が必要な怪我人の数に満足できなくなってしまった。

## スキル

### パッシブ

**応急処置**：敵の行動後、任意の味方キャラのHPが40%未満の場合、会場の救急隊員が【錬金容器】を1回発動する。（1ターンにつき最大1回まで発動）

**森の鈴**：自身のHP割合が50%未満の場合、回復率が100%アップする。さらに回復後、対象に2ターンの【スペル強化Ⅰ】状態を付与する。

**尽きぬ情熱**：自身のアルティメットの獲得に必要なMP-2。

### スペル

**固有慣習・ランク1**：単体攻撃。150%のメンタルダメージを与える。命中時、1ターンの間、対象の被ダメージを20%アップさせる。

**固有慣習・ランク2**：単体攻撃。250%のメンタルダメージを与える。命中すると、1ターンの間、対象の被ダメージを20%アップさせる。

**錬金容器・ランク1**：範囲回復。味方全員のHPを発動者の攻撃力×80%分回復する。さらに追加で【強固】を1スタック付与する。

**錬金容器・ランク2**：範囲回復。味方全員のHPを発動者の攻撃力×120%分回復する。さらに追加で【強固】を1スタック付与する。

### アルティメット

**２６の副反応**：単体攻撃。450%のメンタルダメージを与え、自身のMPが1増える。命中時、対象に1ターンの【気絶】状態を付与する。

## 状態

- **スペル強化Ⅰ**：ターン開始時、ランダムでスペル1枚のランク+1。
- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Sports Physician | 场边急救员 | 場邊急救員 | 会場の救急隊員 | 장외 구급대원 |
