---
title: "「扉」の中にあるもの"
description: "「扉」の中にあるものは深眠域に登場する木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "The Thing That Dwells Within the \"Gate\""
  - "“門”中物"
  - "“门”中物"
  - "‘문’ 너머의 존재"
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
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第52期 EX-7・バトル1 | 深眠域 | 洞察3 Lv.45 | 470,468 |
| 第52期 EX-7・バトル1 | 深眠域 | 洞察3 Lv.45 | 470,468 |

## 紹介

> 悠久の時を経て、「扉」の内側から生まれた「新生児」たち。
>
> 肉体を持ち、呼吸もする彼らは、人間の動きをぎこちなく真似し、あらゆるものを「消化」していく。彼らにとって、「融合して一体となる」ことこそが最も効率の良い「勉強」なのだ。

## スキル

### パッシブ

**扉の中の幻影**：ターン終了時、自身が最大HPの20%分のHPを回復する。攻撃を受けると、自身に【燃焼】を3スタック付与する。（1ターンにつき2回まで）

**身を焦がす苦痛**：攻撃を受けると、自身に付与されている【燃焼】1スタックにつき、自身のクリティカル防御力-3%。

### スペル

**溶解・ランク1**：単体攻撃。180%のメンタルダメージを与える。残りHPが50%を上回る場合、最大HPの5%を失い、追加で50%のメンタルダメージを与える。

**溶解・ランク2**：単体攻撃。200%のメンタルダメージを与える。残りHPが50%を上回る場合、最大HPの5%を失い、追加で80%のメンタルダメージを与える。

**派生・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与え、対象に【骨蝕】を1スタック付与する。

**派生・ランク2**：範囲攻撃。敵2体に225%のメンタルダメージを与え、対象に【骨蝕】を2スタック付与する。

### アルティメット

**血肉によって築かれたもの**：範囲攻撃。敵全員に400%のメンタルダメージを与える。メインターゲットが【骨蝕】状態の場合、この攻撃時、HP吸収率が20%アップする。

## 状態

- **燃焼**：被回復効果が15%ダウンする（この効果は累積不可）。ターン終了時、所持者の攻撃力×4%分のジェネシスダメージを受ける。（最大30スタック。複数の燃焼は1つの【状態異常】と見なされ、効果発生後、スタック数が半分差し引かれる）
- **骨蝕**：ターン終了時、発動者の攻撃力×5%分のジェネシスダメージを受ける。（スタック可能）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| The Thing That Dwells Within the "Gate" | “门”中物 | “門”中物 | 「扉」の中にあるもの | ‘문’ 너머의 존재 |
