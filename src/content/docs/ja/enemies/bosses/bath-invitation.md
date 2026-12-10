---
title: "「共浴の誘い」"
description: "「共浴の誘い」は残響の島と深眠域に登場する霊と星本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "「共浴の誘い」のスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "\"Bath Invitation\""
  - "“共浴邀約”"
  - "“共浴邀约”"
  - "‘목욕 초대’"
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
| 本源 | 霊、星 |
| ダメージタイプ | メンタル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/)、[深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | 本源 | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- | --- |
| 新時代の象徴 SP-1 | 残響の島 | 霊 | 洞察3 Lv.45 | 902,315 | 1 |
| 第53期 EX-7・バトル2 | 深眠域 | 星 | 洞察3 Lv.45 | 389,857 | 2 |

## 紹介

> 「美しい彼女」からの入浴の誘い。
>
> 浴槽は血で染まり、キレイな肌は腐り果て、笑い声は悲鳴に変わる。一瞬の素晴らしさの裏にあるのは、永遠の代償だ。

## スキルセット 1

新時代の象徴 SP-1・残響の島

### パッシブ

**怪談実体験**：攻撃を受けると、ストレス+10、攻撃者に【戦慄】を1スタック付与する（1ターンにつき最大3回まで発動）。自身に【状態異常】が4つ以上ある場合、本パッシブスキルが無効になる。

**怪談の再演**：攻撃時、追加で自身の攻撃力×200%分のジェネシスダメージを与える。

**粘質物剥離**：ターン終了時、取れた粘着跡を2体召喚する。

### スペル

**溢れる血潮・ランク1**：範囲攻撃。敵2体に100%のメンタルダメージを与える。攻撃後、対象に【猛毒の傷口】を1スタック付与する。

**溢れる血潮・ランク2**：範囲攻撃。敵2体に100%のメンタルダメージを与える。攻撃後、対象に【猛毒の傷口】を2スタック付与する。

**漂う悪臭・ランク1**：範囲デバフ。2ターンの間、敵全員の与ダメージを20%ダウンさせる。

**漂う悪臭・ランク2**：範囲デバフ。2ターンの間、敵全員の与ダメージを25%ダウンさせる。

### アルティメット

**溺れる幻滅**：範囲攻撃。敵全員に200%のメンタルダメージを与える。その後、対象に【猛毒の傷口】を3スタック付与する。

## スキルセット 2

第53期 EX-7・バトル2・深眠域

### パッシブ

**怪談実体験**：攻撃を受けると、ストレス+10、攻撃者に【戦慄】を1スタック付与する（1ターンにつき最大3回まで発動）。自身に【状態異常】が4つ以上ある場合、本パッシブスキルが無効になる。

### スペル

**溢れる血潮・ランク1**：範囲攻撃。敵2体に100%のメンタルダメージを与える。攻撃後、対象に【猛毒の傷口】を1スタック付与する。

**溢れる血潮・ランク2**：範囲攻撃。敵2体に100%のメンタルダメージを与える。攻撃後、対象に【猛毒の傷口】を2スタック付与する。

**漂う悪臭・ランク1**：範囲デバフ。2ターンの間、敵全員の与ダメージを20%ダウンさせる。

**漂う悪臭・ランク2**：範囲デバフ。2ターンの間、敵全員の与ダメージを25%ダウンさせる。

### アルティメット

**溺れる幻滅**：範囲攻撃。敵全員に200%のメンタルダメージを与える。その後、対象に【猛毒の傷口】を3スタック付与する。

## 状態

- **戦慄**：ダメージ軽減-5%、ターン終了時、付与されている対象が残りHP×3%分のジェネシスダメージを受ける。ヒール・バフ・カウンター・チャネル系スペルの対象に選ばれた時、本状態を1スタック解除する。ターン終了時に10スタックになった場合、追加で残りHPの90%を失う。（最大10回までスタック可能）
- **猛毒の傷口**：受けるジェネシスダメージが10%アップする。攻撃を受けた時、追加で自身の攻撃力×20%分のジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| "Bath Invitation" | “共浴邀约” | “共浴邀約” | 「共浴の誘い」 | ‘목욕 초대’ |
