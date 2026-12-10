---
title: "ロード・紳士カーバンクル"
description: "ロード・紳士カーバンクルは残響の島と深眠域に登場する木本源のボスで、メンタルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "ロード・紳士カーバンクルのスキルはステージによって違う。"
lastVerified: 2026-12-09
aliases:
  - "Refined Lordbuncle"
  - "紳士卡邦克魯之主"
  - "绅士卡邦克鲁之主"
  - "신사 카벙클의 왕"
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
| 本源 | 木 |
| ダメージタイプ | メンタル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/)、[深眠域](/ja/enemies/limbo/) |

## ステージ

| ステージ | モード | レベル | HP | スキルセット |
| --- | --- | --- | --- | --- |
| 演劇の投影 5 | 残響の島 | 洞察3 Lv.10 | 150,599 | 1 |
| 第59期 EX-5・バトル1 | 深眠域 | 洞察3 Lv.10 | 57,549 | 2 |

## 紹介

> 人間の習俗を真似る魔精の領主。
>
> そのマナーや振る舞いに、もっともこだわりのある人間の紳士でさえ文句をつけることはできないだろう。魔精の領主はそれを自負してきた。もし意識を保つことができれば、尚更良いのだが。

## スキルセット 1

演劇の投影 5・残響の島

### パッシブ

**紳士精神**：攻撃を受けると、攻撃者に【御ハット】を1スタック付与する。【御ハット】状態の対象を攻撃する時、自身の攻撃力×50%分のジェネシスダメージを与え、【御ハット】を1スタック消費する。

**鋭い嗅覚**：HPが30%以下の敵を攻撃する時、与ダメージが15%アップする。

**けだものは火に弱い**：再生率が100%アップする。ターン終了時、残りの燃焼1スタックにつき、自身に【焦げ臭さ】を1スタック付与する。

### スペル

**体裁を保て！・ランク1**：単体攻撃。150%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×40%分回復する。

**体裁を保て！・ランク2**：単体攻撃。225%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×60%分回復する。

**これは品格だ！・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**これは品格だ！・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与える。命中時、対象のMP-1。

### アルティメット

**礼儀大全ページ357**：範囲攻撃。敵全員に300%のメンタルダメージを与える。攻撃後、対象に【虚弱】を1スタック付与する。

## スキルセット 2

第59期 EX-5・バトル1・深眠域

### パッシブ

**紳士精神**：攻撃を受けると、攻撃者に【御ハット】を1スタック付与する。【御ハット】状態の対象を攻撃する時、自身の攻撃力×50%分のジェネシスダメージを与え、【御ハット】を1スタック消費する。

**鋭い嗅覚**：HPが30%以下の敵を攻撃する時、与ダメージが15%アップする。

### スペル

**体裁を保て！・ランク1**：単体攻撃。150%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×40%分回復する。

**体裁を保て！・ランク2**：単体攻撃。225%のメンタルダメージを与える。また最もHPの低い味方キャラのHPを発動者の攻撃力×60%分回復する。

**これは品格だ！・ランク1**：範囲攻撃。敵2体に150%のメンタルダメージを与える。

**これは品格だ！・ランク2**：範囲攻撃。敵2体に150%のメンタルダメージを与える。命中時、対象のMP-1。

### アルティメット

**礼儀大全ページ357**：範囲攻撃。敵全員に300%のメンタルダメージを与える。攻撃後、対象に【虚弱】を1スタック付与する。

## 状態

- **御ハット**：紳士たちからの攻撃を受けた時、追加でジェネシスダメージを受ける。
- **焦げ臭さ**：再生率-1%。10スタックになると、【「おいら燃えテル」】に変化する。（焦げ臭さは1ターン持続）
- **虚弱**：攻撃する時、ダメージボーナス-25%。（発動すると1スタック減少）
- **「おいら燃えテル」**：行動不能。1ターンの間、再生率-100%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Refined Lordbuncle | 绅士卡邦克鲁之主 | 紳士卡邦克魯之主 | ロード・紳士カーバンクル | 신사 카벙클의 왕 |
