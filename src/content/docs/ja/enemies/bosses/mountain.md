---
title: "「動かざる者」"
description: "「動かざる者」は明晰域に登場する知と木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "\"Mountain\""
  - "“不可撼動者”"
  - "“不可撼动者”"
  - "‘흔들리지 않는 자’"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekWalk_2HeartResultView.lua（明晰域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, weekwalk_ver2.json, weekwalk_ver2_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 知、木 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP |
| --- | --- | --- | --- | --- |
| 第9期 EX-3・バトル2 | 明晰域 | 知 | 洞察3 Lv.20 | 506,734 |
| 第20期 EX-3・バトル2 | 明晰域 | 木 | 洞察3 Lv.20 | 506,734 |

## 紹介

> 手がかりによると、これはコスモスの賢者である。
>
> どの英雄伝説もクライマックスに近づくと、必ずこのような人物が現れる。冷酷で強大、傲慢、そしてあなたが待ち望んだ戦いを引き起こす者。たとえ彼から手先の力をすべて奪ったとしても、このコスモスの賢者は、自らの実力を固く信じている。さあ、今こそ彼を打ち倒す時だ。あなたの旅は、決してここで終わらないから。

## スキル

### パッシブ

**仇讐-殺人鬼**：HPが0になる攻撃を受けても踏み止まり、自身の【ステータス低下】【状態異常】【行動阻害】を解除し、1ターンの【弱体無効】になり、最大HP100%分のHPを回復する。さらに毎ターンの開始時、【ブラッディハンティング】を2スタック獲得する。（最大1回まで発動）

**血の狂乱**：【ブラッディハンティング】状態の時、与ダメージが30%アップする。

### スペル

**開頭手術・ランク1**：単体攻撃。100%のリアルダメージを与える。命中時、対象に1ターンの【流血】状態を付与する。

**開頭手術・ランク2**：単体攻撃。100%のリアルダメージを与える。命中時、対象に2ターンの【流血】状態を付与する。

**血肉の絞首刑・ランク1**：単体攻撃。175%のリアルダメージを与える。対象が【状態異常】の場合、この攻撃のダメージが30%アップする。

**血肉の絞首刑・ランク2**：単体攻撃。225%のリアルダメージを与える。対象が【状態異常】の場合、この攻撃のダメージが30%アップする。

### アルティメット

**狂気症候群**：単体攻撃。450%のリアルダメージを与え、自身に【ブラッディハンティング】を2スタック付与する。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **弱体無効**：【ステータス低下】【状態異常】【行動阻害】にかからなくなる。
- **ブラッディハンティング**：攻撃を受けた時、その攻撃者にスペル-【開頭手術】を1回発動する。（発動すると1スタック減少）
- **流血**：行動終了後、発動者の攻撃力×100%のジェネシスダメージを受ける。
- **開頭手術**：ダメージを与え、対象に【流血】を付与する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| "Mountain" | “不可撼动者” | “不可撼動者” | 「動かざる者」 | ‘흔들리지 않는 자’ |
