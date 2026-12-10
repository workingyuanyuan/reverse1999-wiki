---
title: "アシュラ像・恚"
description: "アシュラ像・恚は残響の島と深眠域に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アシュラ像・恚のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Asura Statue (Anger)"
  - "阿修羅像·怒"
  - "阿修罗像·怒"
  - "아수라상·노"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerConfig.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerEpisodeMo.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：WeekwalkElementInfoMO.lua（深眠域）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json, weekwalk.json, weekwalk_scene.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/)、[深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 星体の悪兆 10 | 残響の島 | 洞察2 Lv.40 | 38,590 | 1 |
| 第54期 EX-7・バトル1 | 深眠域 | 洞察3 Lv.45 | 780,581 | 2 |

## 紹介

> 石窟の中のアシュラ像――闘争。
>
> 千眼千面、因縁の化身、雷のように変幻自在。

## スキルセット 1

星体の悪兆 10・残響の島

### パッシブ

**土崩瓦解Ⅱ**：バトル開始時、最大HP×30%分の【円満の加護】を獲得する（最大1回まで発動）。【円満の加護】を失うと、2ターンの【割れ物】状態になる。

### スペル

**忿怒の形・ランク1**：単体攻撃。150%のリアルダメージを与える。最もHP割合の低い味方のHPを発動者の攻撃力×40%分回復する。

**忿怒の形・ランク2**：単体攻撃。225%のリアルダメージを与える。最もHP割合の低い味方のHPを発動者の攻撃力×60%分回復する。

**凶頑の形・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、1ターンの間、対象のクリティカルダメージを30%ダウンさせる。

**凶頑の形・ランク2**：範囲攻撃。敵2体に150%のリアルダメージを与える。命中時、2ターンの間、対象のクリティカルダメージを30%ダウンさせる。

### アルティメット

**善に悪にあらず、天に徳にあらず**：範囲攻撃。敵全員に300%のリアルダメージを与える。自身に【シールド】効果がない場合、3ターンの間、自身の最大HP×30%分の【円満の加護】を獲得する。

## スキルセット 2

第54期 EX-7・バトル1・深眠域

### パッシブ

**土崩瓦解Ⅱ**：バトル開始時、最大HP×50%分の【円満の加護】を獲得する（最大1回まで発動）。【円満の加護】を失うと、2ターンの【割れ物】状態になる。

### スペル

**忿怒の形・ランク1**：単体攻撃。150%のリアルダメージを与える。最もHP割合の低い味方のHPを発動者の攻撃力×40%分回復する。

**忿怒の形・ランク2**：単体攻撃。225%のリアルダメージを与える。最もHP割合の低い味方のHPを発動者の攻撃力×60%分回復する。

**凶頑の形・ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。命中時、1ターンの間、対象のクリティカルダメージを30%ダウンさせる。

**凶頑の形・ランク2**：範囲攻撃。敵2体に150%のリアルダメージを与える。命中時、2ターンの間、対象のクリティカルダメージを30%ダウンさせる。

### アルティメット

**善に悪にあらず、天に徳にあらず**：範囲攻撃。敵全員に300%のリアルダメージを与える。自身に【シールド】効果がない場合、3ターンの間、自身の最大HP×30%分の【円満の加護】を獲得する。

## 状態

- **円満の加護**：シールド。クリティカル防御力+20%。ターン開始時に失ったHPの10%を回復する。割れ物状態にならない。
- **割れ物**：ダメージ軽減-30%、クリティカル防御力-30%。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Asura Statue (Anger) | 阿修罗像·怒 | 阿修羅像·怒 | アシュラ像・恚 | 아수라상·노 |
