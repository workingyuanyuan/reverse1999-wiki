---
title: "獣・マフカ"
description: "獣・マフカは野獣の地に登場する獣本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "獣・マフカのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Beast · Mavka"
  - "獸·露薩爾姬"
  - "兽·露萨尔姬"
  - "야수·루살키"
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
| 本源 | 獣 |
| ダメージタイプ | リアル |
| 登場する章 | [野獣の地](/ja/enemies/resource-stages/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| BW-01 | 野獣の地 | Lv.25 | 3,409 | 1 |
| BW-02 | 野獣の地 | 洞察1 Lv.1 | 5,000 | 2 |
| BW-03 | 野獣の地 | 洞察1 Lv.30 | 9,683 | 2 |
| BW-04 | 野獣の地 | 洞察2 Lv.1 | 11,875 | 2 |
| BW-05 | 野獣の地 | 洞察2 Lv.40 | 19,185 | 2 |
| BW-06 | 野獣の地 | 洞察3 Lv.1 | 25,829 | 2 |

## 紹介

> 獣の本源の魔精。全身びしょ濡れの女性。
>
> 彼女は自分が認めた全ての子どもを胸に抱く。あなたや私を含めて。

## スキルセット 1

BW-01・野獣の地

### パッシブ

**シールド・獣**：バトル開始時、【シールド・獣】を獲得する。シールドが破壊されると、2ターン後に再び【シールド・獣】を獲得する。

**反撃・獣**：攻撃を受けると、反撃する。自身が【シールド・獣】状態の場合、対象に1ターンの【動揺】を付与する。

**針反撃**：シールドが破壊されると、1ターンの【気絶】状態になり、敵全員の【動揺】が解除され、さらに敵のMPが2増える。

### スペル

**悲怨・獣・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

**懲戒・獣・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

### アルティメット

**失われた舞い・獣**：範囲攻撃。敵全員に250%のリアルダメージを与える。命中時、対象のMPを1吸収する。

## スキルセット 2

BW-02・野獣の地、BW-03・野獣の地、BW-04・野獣の地、BW-05・野獣の地、BW-06・野獣の地

### パッシブ

**シールド・獣**：バトル開始時、【シールド・獣】を獲得する。シールドが破壊されると、2ターン後に再び【シールド・獣】を獲得する。

**反撃・獣**：攻撃を受けると、反撃する。自身が【シールド・獣】状態の場合、対象に1ターンの【動揺】を付与する。

**針反撃**：シールドが破壊されると、1ターンの【気絶】状態になり、敵全員の【動揺】が解除され、さらに敵のMPが2増える。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**悲怨・獣・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時のHP吸収率が20%アップする。

**懲戒・獣・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

### アルティメット

**失われた舞い・獣**：範囲攻撃。敵全員に250%のリアルダメージを与える。命中時、対象のMPを1吸収する。

## 状態

- **シールド・獣**：ダメージを防ぐシールド｡存在する間は自身の反撃を強化する。
- **動揺**：MPが得られない。
- **気絶**：行動不能
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Beast · Mavka | 兽·露萨尔姬 | 獸·露薩爾姬 | 獣・マフカ | 야수·루살키 |
