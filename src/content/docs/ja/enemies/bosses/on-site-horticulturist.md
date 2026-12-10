---
title: "会場の園芸師"
description: "会場の園芸師は深眠域に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "On-Site Horticulturist"
  - "場內園藝師"
  - "场内园艺师"
  - "장내 원예사"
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
| 第56期 EX-7・バトル1 | 深眠域 | 洞察3 Lv.45 | 588,085 |

## 紹介

> 会場の美化担当の女性。
>
> 選手の怪我と会場の破損がセットとなっているため、より効率よく仕事をこなすために、彼女は医務室のテントで待機することにした。

## スキル

### パッシブ

**林中の秀木**：自身が【ステータス上昇】【状態強化】の時、与ダメージが20%アップする。

**尽きぬ情熱**：自身のアルティメットの獲得に必要なMP-2。

**連続行動Ⅰ**：行動回数+1。

### スペル

**森に吹く風・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**森に吹く風・ランク2**：単体攻撃。200%のメンタルダメージを与える。命中時、対象に1ターンの【石化】状態を付与する。

**白く輝く露・ランク1**：範囲攻撃。敵2体に120%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**白く輝く露・ランク2**：範囲攻撃。敵2体に180%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### アルティメット

**静寂なる森の中で**：範囲攻撃。敵全員に400%のメンタルダメージを与える。命中時、メインターゲットに1ターンの【石化】状態を付与する。

## 状態

- **石化**：行動不能。リアルダメージを受けると解除される。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| On-Site Horticulturist | 场内园艺师 | 場內園藝師 | 会場の園芸師 | 장내 원예사 |
