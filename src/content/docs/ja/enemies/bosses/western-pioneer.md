---
title: "西部の開拓者"
description: "西部の開拓者は深眠域に登場する木本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Western Pioneer"
  - "西部開拓者"
  - "西部开拓者"
  - "서부 개척자"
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
| 第53期 EX-5・バトル1 | 深眠域 | 洞察3 Lv.10 | 28,771 |

## 紹介

> 冒険心の強い開拓者。
>
> ここは砂塵が舞い、人気のない荒れ地だった。彼女が現れるまでは。

## スキル

### パッシブ

**百眼の奇跡**：ターン終了時、【百眼】が3スタックになると、3スタックを消費し、即座にアルティメットを発動する（1ターンにつき最大1回まで発動）。味方の離脱時、【百眼】を3スタック獲得する。

**荒野の志**：攻撃を受けると、自身のランク1スペルで反撃する。（1ターンにつき最大2回まで発動）

**裂傷弾**：命中後、対象にランダムな【状態異常の集合】の効果を1種類を付与し、2ターン継続する。

### スペル

**散弾のシャワー・ランク1**：単体攻撃。200%のリアルダメージを与え、味方全員にランダムな【煙霧バフの集合】の効果を1種類付与する。自身が【百眼】を1スタック獲得する。

**眼差しの先・ランク1**：単体デバフ。対象に2ターンの【武装解除】状態を付与する。さらに2ターンの【デバフの集合】の効果を2種類付与する。

### アルティメット

**照星の導き**：単体攻撃。500%のリアルダメージを与える。味方全員にランダムな【煙霧バフの集合】の効果を2種類付与し、2ターン継続する。敵全員にランダムな【デバフの集合】の効果を2種類付与し、2ターン継続する。

## 状態

- **百眼**：ターン終了時、3スタック以上の場合、即座にアルティメットを発動する。
- **状態異常の集合**：合計5種類の効果がある：【傷口】、【汚染】、【中毒】、【腐蝕】、【流血】。（未所持の効果が優先付与される）
- **煙霧バフの集合**：HPやクリティカルテクニック以外の、各種ステータス上昇効果が含まれる。
- **武装解除**：アタック系スペルが使用できない。
- **デバフの集合**：合計6種類の効果がある：クリティカル防御力-30%、リアル防御力-20%、メンタル防御力-20%、【盲目】、【ミスエイム】、【裂傷Ⅰ】。（未所持の効果が優先付与される）
- **傷口**：攻撃を受けた時、追加で自身の攻撃力×20%分のジェネシスダメージを受ける。
- **汚染**：行動終了後、発動者の攻撃力×20%のジェネシスダメージを受ける。（スタック可）
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）
- **腐蝕**：ターン終了時、所有者の残りHPに基づいたジェネシスダメージを受ける。
- **流血**：行動終了後、発動者の攻撃力×100%のジェネシスダメージを受ける。
- **盲目**：単体攻撃時、ダメージボーナス-30%。
- **ミスエイム**：範囲攻撃時、ダメージボーナス-30%。
- **裂傷Ⅰ**：攻撃を受けた時、追加で発動者の攻撃力×20%分のジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Western Pioneer | 西部开拓者 | 西部開拓者 | 西部の開拓者 | 서부 개척자 |
