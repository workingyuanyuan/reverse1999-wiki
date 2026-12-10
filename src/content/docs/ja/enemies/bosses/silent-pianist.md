---
title: "沈黙のピアニスト"
description: "沈黙のピアニストは深眠域に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Silent Pianist"
  - "緘默鋼琴師"
  - "缄默钢琴师"
  - "침묵의 피아니스트"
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
| 第49期 EX-5・バトル2 | 深眠域 | 洞察3 Lv.10 | 80,683 |

## 紹介

> 彼は自分の思考を指先のタッチに変える。音楽では会話ができないなんて誰が決めた？

## スキル

### パッシブ

**意固地**：HPが10%減少するごとに、被ダメージが5%ダウンする。

**ミュオソティス**：攻撃を受けてHPが50%以下になると、失ったHPの50%を回復し、【復讐の人形】状態になる。（最大1回まで発動）

**連続行動Ⅰ**：行動回数+1。

**悲愴の協奏Ⅱ**：ターン開始時、自身が【ステータス上昇】【状態強化】の場合、【音律】を1スタック獲得する。アルティメット攻撃を受けた時、自身の【ステータス上昇】【状態強化】を全て解除する。

**序曲**：フィールド上に他の味方がいない場合、行動1回につき【音律】を3スタック獲得する。

### スペル

**深淵の楽章・ランク1**：単体攻撃。100%のメンタルダメージを与える。自身が2つ以上の【ステータス上昇】【状態強化】の場合、対象に1ターンの【石化】状態を付与する。

**深淵の楽章・ランク2**：単体攻撃。150%のメンタルダメージを与える。自身が2つ以上の【ステータス上昇】【状態強化】の場合、対象に1ターンの【石化】状態と1スタックの【脆弱】を付与する。

**虚空の楽章・ランク1**：範囲攻撃。敵2体に135%のメンタルダメージを与える。また自身にかかる【ステータス上昇】【状態強化】1つにつき、追加で15%のメンタルダメージを与える。

**虚空の楽章・ランク2**：範囲攻撃。敵2体に200%のメンタルダメージを与える。また自身にかかる【ステータス上昇】【状態強化】1つにつき、追加で25%のメンタルダメージを与える。

### アルティメット

**地獄から見上げる天国**：範囲攻撃。敵全員に240%のメンタルジェネシスダメージを与える。命中時、対象に3ターンの【腐蝕】状態を付与し、毎ターンの終了時に残りHP×35%分（発動者の最大HP×35%を超えない）のジェネシスダメージを与える。

## 状態

- **復讐の人形**：ダメージボーナス+30%、HP吸収率+30%。行動終了後に残りHPの15%を失う。（解除不可）
- **音律**：ダメージボーナス+2%。（スタック可）
- **石化**：行動不能。リアルダメージを受けると解除される。
- **脆弱**：攻撃を受けた時、ダメージ軽減-50%。（発動すると1スタック減少）
- **腐蝕**：ターン終了時、所有者の残りHPに基づいたジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Silent Pianist | 缄默钢琴师 | 緘默鋼琴師 | 沈黙のピアニスト | 침묵의 피아니스트 |
