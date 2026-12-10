---
title: "星・マフカ"
description: "星・マフカは流星の丘に登場する星本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "星・マフカのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Star · Mavka"
  - "星·露薩爾姬"
  - "星·露萨尔姬"
  - "천체·루살키"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 星 |
| ダメージタイプ | メンタル |
| 登場する章 | [流星の丘](/ja/enemies/resource-stages/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| SL-01 | 流星の丘 | Lv.25 | 3,409 | 1 |
| SL-02 | 流星の丘 | 洞察1 Lv.1 | 5,000 | 2 |
| SL-03 | 流星の丘 | 洞察1 Lv.30 | 9,683 | 2 |
| SL-04 | 流星の丘 | 洞察2 Lv.1 | 11,875 | 2 |
| SL-05 | 流星の丘 | 洞察2 Lv.40 | 19,185 | 2 |
| SL-06 | 流星の丘 | 洞察3 Lv.1 | 25,829 | 2 |

## 紹介

> 星の本源の魔精。全身びしょ濡れの女性。
>
> 彼女はやって来る全ての人にやさしく声をかける。彼女はフレンドリーである。しかし、それゆえにより危険になる。

## スキルセット 1

SL-01・流星の丘

### パッシブ

**シールド・星**：バトル開始時、【シールド・星】を獲得する。シールドが破壊されると、2ターン後に再び【シールド・星】を獲得する。

**反撃・星**：攻撃を受けると、反撃する。自身が【シールド・星】状態の場合、1ターンの間、対象のクリティカル耐性率を100%ダウンさせる。

**針反撃**：シールドが破壊されると、1ターンの【気絶】状態になり、敵全員が1ターンの【隕星の祝福】状態になる。

### スペル

**悲怨・星・ランク1**：単体攻撃。150%のメンタルダメージを与える。またこの攻撃時のクリティカル率+30%、クリティカルダメージ+40%。

**懲戒・星・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**失われた舞い・星**：範囲攻撃。敵全員に350%のメンタルダメージを与える。命中時、対象の全てのスペルランクを1減らす。

## スキルセット 2

SL-02・流星の丘、SL-03・流星の丘、SL-04・流星の丘、SL-05・流星の丘、SL-06・流星の丘

### パッシブ

**シールド・星**：バトル開始時、【シールド・星】を獲得する。シールドが破壊されると、2ターン後に再び【シールド・星】を獲得する。

**反撃・星**：攻撃を受けると、反撃する。自身が【シールド・星】状態の場合、1ターンの間、対象のクリティカル耐性率を100%ダウンさせる。

**針反撃**：シールドが破壊されると、1ターンの【気絶】状態になり、敵全員が1ターンの【隕星の祝福】状態になる。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**悲怨・星・ランク1**：単体攻撃。150%のメンタルダメージを与える。またこの攻撃時のクリティカル率+30%、クリティカルダメージ+40%。

**懲戒・星・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

### アルティメット

**失われた舞い・星**：範囲攻撃。敵全員に350%のメンタルダメージを与える。命中時、対象の全てのスペルランクを1減らす。

## 状態

- **シールド・星**：ダメージを防ぐシールド｡存在する間は自身の反撃を強化する。
- **気絶**：行動不能
- **隕星の祝福**：ターン開始時、全てのスペルランク+1。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Star · Mavka | 星·露萨尔姬 | 星·露薩爾姬 | 星・マフカ | 천체·루살키 |
