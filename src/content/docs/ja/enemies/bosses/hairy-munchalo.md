---
title: "毛の多いノロリン"
description: "毛の多いノロリンは深眠域に登場する霊本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Hairy Munchalo"
  - "多毛的慢慢吞"
  - "털복숭이 느림보"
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
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第51期 EX-7・バトル1 | 深眠域 | 洞察3 Lv.45 | 367,553 |

## 紹介

> いつも何かを噛んでいる魔精。
>
> 旺盛な食欲と高い栄養吸収率により、その体毛はしなやかで、艶かな光沢を放っている。その毛並みに一度でも触れた飼育員は、例外なくその魅力の虜となる。

## スキル

### パッシブ

**大食い**：すべての【ステータス低下】を無効化する。毎回行動後、【大きくなる】を2スタック獲得する。ターン終了時、敵全員がノロリンの最大HP×0.5%分のHPを失う。

**ノーモアノロリン**：ターン開始時、【大きくなる】を1スタック獲得する。

**もふもふ**：バトル開始時及びターン開始時、【もふもふ】を10スタック獲得する。ターン終了時、自身の燃焼1スタックにつき、【もふもふ】を1スタック失う。

### スペル

**丈夫な歯・ランク1**：自己回復。攻撃力×200%分のHPを回復する。

**断熱層・ランク1**：自己バフ。【強固】を3スタック獲得する。

### アルティメット

**ずっと食べている**：自己回復。失ったHPの20%を回復し、【大きくなる】を10スタック獲得する。

## 状態

- **大きくなる**：最大HPが1%アップする。（スタック可能）
- **もふもふ**：ダメージ軽減+5%、クリティカル耐性率+10%、クリティカル防御力+10%。（最大10スタック、解除不可）
- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Hairy Munchalo | 多毛的慢慢吞 | 多毛的慢慢吞 | 毛の多いノロリン | 털복숭이 느림보 |
