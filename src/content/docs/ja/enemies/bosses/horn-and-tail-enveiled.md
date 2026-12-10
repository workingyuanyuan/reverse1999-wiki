---
title: "角と尻尾の虚像"
description: "角と尻尾の虚像は深眠域に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Horn and Tail Enveiled"
  - "角與尾的虛像"
  - "角与尾的虚像"
  - "뿔과 꼬리의 허상"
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
| ダメージタイプ | リアル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第51期 EX-7・バトル2 | 深眠域 | 洞察3 Lv.45 | 441,063 |

## 紹介

> 特殊な意識体の化身。霧に包まれ、ぼんやりとした姿で世に現れる。
>
> 信者たちが崇拝するトーテムのような外見を持ちながら、闇夜に朽ちた死体のようにも見える。牧神の迷宮で生まれ、堕落と罪悪の中で救いを求めている。

## スキル

### パッシブ

**追加のおもてなし**：ターン開始時、一番左側の敵に【尽きぬ抱擁】を1回発動し、自身のMP+1。

**注目の儀式**：敵ターン開始時、前のターンに最初に自らスペルを使用した敵に1ターンの【あらわ】状態を付与する。

**繁衍崇拜**：MP減少を無効化する。範囲攻撃を受けた時、被ダメージが70%ダウンする。範囲攻撃を3回受けるたびに、ランク1スペル1で1回攻撃する。

### スペル

**いばらに愛・ランク1**：単体攻撃。200%のリアルダメージを与える。【あらわ】状態の対象を優先して攻撃する。攻撃後、対象を3つ前の位置に移動させ、3ターンの【重傷】状態を付与する。

**尽きぬ抱擁・ランク1**：単体攻撃。200%のリアルダメージを与える。対象に【惑わし】状態がある場合、追加で250%のリアルダメージを与える。そうでない場合、攻撃後、対象に4ターンの【惑わし】状態を付与する。自ら発動することはない

### アルティメット

**共に深淵に堕ちましょう**：範囲攻撃。敵全員に250%のリアルダメージを与える。攻撃後、対象のMP-5、ランダムな対象を2つ前の位置に移動させる。対象が【惑わし】状態の場合、対象が攻撃力×200%分のHPを回復する。

## 状態

- **尽きぬ抱擁**：単体攻撃。200%のリアルダメージを与える。対象に【惑わし】状態がある場合、追加で250%のリアルダメージを与える。そうでない場合、攻撃後、対象に4ターンの【惑わし】状態を付与する。自ら発動することはない
- **あらわ**：ダメージ軽減-25%、【いばらに愛】の攻撃対象となる。
- **重傷**：被回復効果-50%。
- **惑わし**：ダメージ軽減-40%、ダメージボーナス+40%。MPが減少しなくなる。
- **いばらに愛**：単体攻撃。200%のリアルダメージを与える。【あらわ】状態の対象を優先して攻撃する。攻撃後、対象を3つ前の位置に移動させ、3ターンの【重傷】状態を付与する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Horn and Tail Enveiled | 角与尾的虚像 | 角與尾的虛像 | 角と尻尾の虚像 | 뿔과 꼬리의 허상 |
