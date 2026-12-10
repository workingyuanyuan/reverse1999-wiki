---
title: "墜落の予感"
description: "墜落の予感は明晰域に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Premonition of Falling"
  - "墜落預感"
  - "坠落预感"
  - "추락의 예감"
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
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第8期 EX-3・バトル2 | 明晰域 | 洞察3 Lv.20 | 257,136 |
| 第19期 EX-3・バトル2 | 明晰域 | 洞察3 Lv.20 | 257,136 |

## 紹介

> どうにも抑えられない豊かな想像力。
>
> 決して諦めているのではないが、滅多にない体験に、新鮮な面白みを感じているだけだ。

## スキル

### パッシブ

**アルティメット余波Ⅰ**：アルティメットの発動後、自身に【激昂】を1スタック付与する。

### スペル

**明滅の燐火・ランク1**：単体攻撃。160%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**明滅の燐火・ランク2**：単体攻撃。240%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**混乱の灼熱・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**混乱の灼熱・ランク2**：範囲攻撃。敵2体に225%のメンタルダメージを与える。

### アルティメット

**荒野にて焼き尽くす**：範囲攻撃。敵全員に270%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

## 状態

- **激昂**：攻撃する時、ダメージボーナス+50%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Premonition of Falling | 坠落预感 | 墜落預感 | 墜落の予感 | 추락의 예감 |
