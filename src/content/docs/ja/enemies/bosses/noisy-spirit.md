---
title: "騒がしい幽霊"
description: "騒がしい幽霊は深眠域に登場する霊本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Noisy Spirit"
  - "吵鬧的幽靈"
  - "吵闹的幽灵"
  - "시끄러운 유령"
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
| ダメージタイプ | メンタル |
| 登場する章 | [深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第54期 EX-5・バトル2 | 深眠域 | 洞察3 Lv.10 | 51,548 |

## 紹介

> 人の注意を引こうとする幽霊。
>
> 家具は勝手に動き、蛇口は閉まらず、時計は間違った時間に鳴る…どうやらこれは集団犯行のようだ。

## スキル

### パッシブ

**いい子**：バトル開始時、2ターンの【隠匿】状態になる。（最大1回まで発動）

**いい子Ⅱ**：バトル開始時、再生率が10%アップする。

**連続行動Ⅰ**：行動回数+1。

**阻害耐性**：ターン終了時、【行動阻害】にかかっていると、自身に【阻害耐性】を1スタック付与する。

### スペル

**悪ふざけ・ランク1**：単体攻撃。160%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**悪ふざけ・ランク2**：単体攻撃。240%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**耳打ち・ランク1**：単体攻撃。200%のメンタルダメージを与える。

**耳打ち・ランク2**：単体攻撃。200%のメンタルダメージを与える。命中すると、2ターンの間、対象のメンタル防御力を25%ダウンさせる。

### アルティメット

**太陽の光は優しくない**：自己カウンター。3ターンの間、【挑発】状態になり、被ダメージが20%ダウンし、再生率が20%アップする。さらに1ターンの【隠匿】状態になる。

## 状態

- **隠匿**：アルティメット以外のリアルダメージを回避する。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **阻害耐性**：4回までスタックすると、バトル終了時まで行動阻害にかからなくなる。
- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Noisy Spirit | 吵闹的幽灵 | 吵鬧的幽靈 | 騒がしい幽霊 | 시끄러운 유령 |
