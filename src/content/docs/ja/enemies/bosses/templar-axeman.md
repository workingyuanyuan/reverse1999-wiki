---
title: "テンプル騎士・斧兵"
description: "テンプル騎士・斧兵は明晰域に登場する岩と星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "テンプル騎士・斧兵のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Templar Axeman"
  - "聖殿騎士·斧兵"
  - "圣殿骑士·斧兵"
  - "템플 기사단·도끼병"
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
| 本源 | 岩、星 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 第7期 EX-4・バトル1 | 明晰域 | 岩 | 洞察3 Lv.45 | 192,015 | 1 |
| 第7期 EX-4・バトル2 | 明晰域 | 星 | 洞察3 Lv.45 | 523,122 | 2 |

## 紹介

> テンプル騎士団の斧兵。
>
> 暴力をもって正義を守る時はある。そして、血を求める斧もある。

## スキルセット 1

第7期 EX-4・バトル1・明晰域

### パッシブ

**聖職者の特権**：バトル開始時及び2ターンごとに、自身のHPが50%を上回る場合、2ターンの間、リアル防御力とメンタル防御力が50%アップする。

自身のHPが50%未満の場合、自身の【ステータス上昇】を1種類解除し、【目撃値】が最大になる。

**信仰の協働**：攻撃による味方の被ダメージの50%は自身が分担する。

**チャージ**：【目撃値】が最大になると、自身が2ターンの【チャージ】状態になる。【チャージ】状態を失うと、【目撃値】をリセットする。

**目撃値**：【暗殺】攻撃を受けた時、被ダメージが50%アップする。

毎ターン、目撃値が増加する。

目撃値が0、または低い状態で任意の攻撃を受けると、【暗殺】が発動する。

中目撃値または高目撃値状態の場合、被ダメージが30%ダウンする。

高目撃値状態になると、最大HP×30%分の【シールド】を獲得する。【シールド】が破られると、目撃値が0になる。

### スペル

**擁護・ランク1**：単体攻撃。200%のリアルダメージを与える。自身のHPが50%を上回る場合、1ターンの【挑発】を獲得する。

**擁護・ランク2**：単体攻撃。300%のリアルダメージを与える。自身のHPが50%を上回る場合、1ターンの【挑発】を獲得する。

**警戒・ランク1**：単体攻撃。200%のリアルダメージを与え、自身の【目撃値】が増加する。

**警戒・ランク2**：単体攻撃。300%のリアルダメージを与え、自身の【目撃値】が増加する。

### アルティメット

**支配者の審判**：単体攻撃。300%のリアルダメージを与える。2ターンの間、自身の被ダメージが50%ダウンする。

## スキルセット 2

第7期 EX-4・バトル2・明晰域

### パッシブ

**聖職者の特権**：バトル開始時及び2ターンごとに、自身のHPが50%を上回る場合、2ターンの間、リアル防御力とメンタル防御力が50%アップする。

自身のHPが50%未満の場合、自身の【ステータス上昇】を1種類解除し、【目撃値】が最大になる。

**信仰の協働**：攻撃による味方の被ダメージの50%は自身が分担する。

**チャージ**：【目撃値】が最大になると、自身が2ターンの【チャージ】状態になる。【チャージ】状態を失うと、【目撃値】をリセットする。

**目撃値**：【暗殺】攻撃を受けた時、被ダメージが50%アップする。

毎ターン、目撃値が増加する。

目撃値が0、または低い状態で任意の攻撃を受けると、【暗殺】が発動する。

中目撃値または高目撃値状態の場合、被ダメージが30%ダウンする。

高目撃値状態になると、最大HP×30%分の【シールド】を獲得する。【シールド】が破られると、目撃値が0になる。

### スペル

**擁護・ランク1**：単体攻撃。200%のリアルダメージを与える。自身のHPが50%を上回る場合、1ターンの【挑発】を獲得する。

**擁護・ランク2**：単体攻撃。300%のリアルダメージを与える。自身のHPが50%を上回る場合、1ターンの【挑発】を獲得する。

**警戒・ランク1**：単体攻撃。200%のリアルダメージを与え、自身の【目撃値】が増加する。

**警戒・ランク2**：単体攻撃。300%のリアルダメージを与え、自身の【目撃値】が増加する。

### アルティメット

**支配者の審判**：単体攻撃。300%のリアルダメージを与える。2ターンの間、自身の被ダメージが50%ダウンする。

## 状態

- **目撃値**：【暗殺】攻撃を受けた時、被ダメージが50%アップする。

  目撃値が0、または低い状態で任意の攻撃を受けると、【暗殺】が発動する。

  中目撃値または高目撃値状態の場合、被ダメージが30%ダウンする。

  高目撃値状態になると、最大HP×30%分の【シールド】を獲得する。【シールド】が破られると、目撃値が0になる。
- **チャージ**：3回までスタックすると、パワーショットを発動する。
- **暗殺**：対象とのクリティカルテクニックの差100点につき、この攻撃時の最終ダメージボーナスが5%アップする。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。
- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Templar Axeman | 圣殿骑士·斧兵 | 聖殿騎士·斧兵 | テンプル騎士・斧兵 | 템플 기사단·도끼병 |
