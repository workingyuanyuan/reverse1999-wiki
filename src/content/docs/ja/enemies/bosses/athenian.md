---
title: "「アテナイの市民」"
description: "「アテナイの市民」は明晰域に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "\"Athenian\""
  - "“雅典市民”"
  - "‘아테네 시민’"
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
| 本源 | 星 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第7期 EX-4・バトル2 | 明晰域 | 洞察3 Lv.45 | 212,082 |

## 紹介

> アテナイ市民に扮したコスモスの兵士。
>
> 彼らは秩序の名のもとに、この賑わいと喜びを混沌へと変えようとしている。

## スキル

### パッシブ

**共同の偽装**：攻撃を受けた時、フィールド上の味方1体につき、被ダメージが15%ダウンする。

**即応防御**：【暗殺】攻撃を受けると、自身の【目撃値】が大幅に増加する。（1ターンにつき最大1回まで発動）

**コスモスのために**：バトル開始時及び3ターンごとに、【至高のコスモス】を獲得する。【暗殺】攻撃を受けると解除される。

### スペル

**体当たり・ランク1**：単体攻撃。160%のメンタルダメージを与える。対象に【ステータス上昇】【状態強化】がない場合、追加で80%のメンタルダメージを与える。

**体当たり・ランク2**：単体攻撃。240%のメンタルダメージを与える。対象に【ステータス上昇】【状態強化】がない場合、追加で80%のメンタルダメージを与える。

**踏みつけ・ランク1**：単体攻撃。200%のメンタルダメージを与える。攻撃後、対象の【ステータス上昇】【状態強化】を1種類解除する。

**踏みつけ・ランク2**：単体攻撃。300%のメンタルダメージを与える。攻撃後、対象の【ステータス上昇】【状態強化】を2種類解除する。

### アルティメット

**コスモスの偽装**：範囲攻撃。敵全員に250%のメンタルダメージを与える。攻撃後、対象の【ステータス上昇】【状態強化】を全て解除する。

## 状態

- **暗殺**：対象とのクリティカルテクニックの差100点につき、この攻撃時の最終ダメージボーナスが5%アップする。
- **目撃値**：【暗殺】攻撃を受けた時、被ダメージが50%アップする。

  目撃値が0、または低い状態で任意の攻撃を受けると、【暗殺】が発動する。

  中目撃値または高目撃値状態の場合、被ダメージが30%ダウンする。

  高目撃値状態になると、最大HP×30%分の【シールド】を獲得する。【シールド】が破られると、目撃値が0になる。
- **至高のコスモス**：スペル威力が40%アップし、貫通率が30%アップする。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| "Athenian" | “雅典市民” | “雅典市民” | 「アテナイの市民」 | ‘아테네 시민’ |
