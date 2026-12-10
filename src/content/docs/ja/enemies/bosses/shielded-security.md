---
title: "機動警察"
description: "機動警察は明晰域に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Shielded Security"
  - "防暴員警"
  - "防暴警察"
  - "진압 경찰"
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
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第12期 EX-3・バトル2 | 明晰域 | 洞察3 Lv.20 | 158,062 |

## 紹介

> 秩序を維持するロンドン警察の一員。生きるため、そして家族のために仕事を頑張る。
>
> 規律を重んじ、変革を望まない彼にとって、シールドは悪党に対する最大の許容である。

## スキル

### パッシブ

**再生Ⅰ**：1MPごとに、再生率が10%アップする。

**虎の威を借る**：ターン開始時、味方が2人以上生存していると、自身のMPが1増える。味方が離脱するごとに、自身のMPが1減少する。

### スペル

**威嚇・ランク1**：範囲攻撃。敵2体に150%のリアルダメージを与える。

**威嚇・ランク2**：範囲攻撃。敵2体に225%のリアルダメージを与える。

**助言・ランク1**：範囲バフ。2ターンの間、味方全員の与ダメージが15%アップし、被ダメージが15%ダウンする。

**助言・ランク2**：範囲バフ。2ターンの間、味方全員の与ダメージが20%アップし、被ダメージが20%ダウンする。

### アルティメット

**武力の勧告**：範囲攻撃。敵全員に250%のリアルダメージを与える。さらに1ターンの間、自身に【挑発】【カウンター：めまい】状態を付与し、被ダメージが50%ダウンする。

## 状態

- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **カウンター：めまい**：攻撃を受けた後、その攻撃者に【めまい】を1スタック付与する。
- **めまい**：2回までスタックすると、気絶効果に変わる。気絶がすでに存在する場合はその効果の持続ターン+1。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Shielded Security | 防暴警察 | 防暴員警 | 機動警察 | 진압 경찰 |
