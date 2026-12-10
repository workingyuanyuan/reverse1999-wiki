---
title: "シヴァ像"
description: "シヴァ像は深眠域に登場する星本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Shiva Statue"
  - "濕婆像"
  - "湿婆像"
  - "시바상"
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
| 本源 | 星 |
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第25期 EX-5・バトル2 | 深眠域 | 洞察3 Lv.10 | 76,116 |
| 第26期 EX-5・バトル2 | 深眠域 | 洞察3 Lv.10 | 76,116 |

## 紹介

> 操られた神像。虚偽と真実の境界線を飛び越えている。
>
> 輪廻は世界の不滅法則を照らし、破滅は輪廻の一環である。

## スキル

### パッシブ

**土崩瓦解Ⅲ**：バトル開始時、最大HP×30%分の【誅罰の加護】を獲得する（最大1回まで発動）。【誅罰の加護】を失うと、2ターンの【割れ物】状態になる。

**石像の化身**：バトル開始時及び3ターンごとに、自身の最大HP×20%分の【石像の化身】を獲得する。ターン開始時、自身が【シールド】状態の場合、1ターンの挑発状態を獲得し、味方に1ターンの【守りの結界】を付与する。

**モーメンタムアップ**：バトル開始時、MP+3。

### スペル

**苦行・ランク1**：単体攻撃。200%のリアルダメージを与える。

**降魔・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、1ターンの間、対象の被ダメージを10%アップさせる。

### アルティメット

**宇宙はここにて終末を**：範囲攻撃。敵全員に300%のリアルダメージを与える。自身のHP吸収率が30%アップし、シールドを失うと無効になる。自身に【シールド】効果がない場合、3ターンの間、自身の最大HP×30%分の【誅罰の加護】を獲得する。

## 状態

- **誅罰の加護**：シールド。クリティカル防御力+20%、ダメージボーナス+20%。割れ物状態にならない。
- **割れ物**：ダメージ軽減-30%、クリティカル防御力-30%。
- **石像の化身**：ダメージ軽減+20%、他の味方を保護する。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。
- **守りの結界**：ダメージ軽減が50%アップし、ターン終了時にMPを1獲得する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Shiva Statue | 湿婆像 | 濕婆像 | シヴァ像 | 시바상 |
