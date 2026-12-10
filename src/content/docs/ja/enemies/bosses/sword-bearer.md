---
title: "剣を持つ者"
description: "剣を持つ者は深眠域に登場する獣と木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Sword Bearer"
  - "執劍之人"
  - "执剑之人"
  - "칼을 든 자"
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
| 本源 | 獣、木 |
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP |
| --- | --- | --- | --- | --- |
| 第48期 EX-6・バトル2 | 深眠域 | 獣 | 洞察3 Lv.20 | 324,750 |
| 第63期 EX-6・バトル2 | 深眠域 | 木 | 洞察3 Lv.20 | 354,750 |

## 紹介

> 鋭い剣を手にする審問官。
>
> 目には目を、歯には歯を。彼女とその肩にある焔は、その言葉を座右の銘にしている。

## スキル

### パッシブ

**テミスの剣**：攻撃時、自身の残りHP割合が対象より高い場合、攻撃力が30%アップする。自身の残りHP割合が対象より低い場合、HP吸収率が60%アップする。

**テミスの天秤**：ターン終了時、最大HPを25%失うたびに、次のターンの行動回数+1。

**盲目者**：ダメージを与えるたびに、【疑念】を1スタック獲得する。メンタルダメージを受けるたびに、【疑念】を1スタック獲得する。【疑念】が10スタックになると、1ターンの【躊躇】状態になる。

**阻害無効**：【行動阻害】の影響を受けない。

### スペル

**強権・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**強権・ランク2**：単体攻撃。200%のメンタルダメージを与え、追加で自身の攻撃力×50%のジェネシスダメージを与える。

### アルティメット

**マベリック・ジャッジメント**：単体攻撃。自身の全ての【ステータス低下】【状態異常】【行動阻害】を解除し、1ターンの【弱体無効】状態になる。対象に400%のメンタルダメージを与え、追加で攻撃力×100%のジェネシスダメージを与える。

## 状態

- **疑念**：ダメージ軽減-5%。（最大10回までスタック可能、解除不可）
- **躊躇**：行動不能、ダメージ軽減-50%、弱体無効無視。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **弱体無効**：【ステータス低下】【状態異常】【行動阻害】にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Sword Bearer | 执剑之人 | 執劍之人 | 剣を持つ者 | 칼을 든 자 |
