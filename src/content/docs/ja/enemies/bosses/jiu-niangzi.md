---
title: "曲娘（ボス）"
description: "曲娘（ボス）は残響の島に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Jiu Niangzi (Boss)"
  - "曲娘（首領）"
  - "曲娘（首领）"
  - "곡랑 (보스)"
  - "Jiu Niangzi"
  - "曲娘"
  - "곡랑"
sources:
  - title: "re1999-data、中国本土版クライアント 113.0.1422：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/tree/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：CharacterDataConfig.lua（敵のHP）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/CharacterDataConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerConfig.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/config/TowerConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：TowerEpisodeMo.lua（残響の島）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/tower/model/TowerEpisodeMo.lua
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json, tower_boss.json, tower_boss_episode.json, tower_boss_time.jsonと各言語のテキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
---
| 項目 | 内容 |
| --- | --- |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [残響の島](/ja/enemies/isle-of-echoes/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 星体の悪兆 SP-1 | 残響の島 | 洞察3 Lv.45 | 336,000 |

## スキル

### パッシブ

**存思**：バトル開始時、【満杯】を3スタック獲得する。ターン終了時、味方全員が持っている【ステータス上昇】【状態強化】【カウンター】【シールド】【チャネル】状態に応じて【満杯】を獲得する。（異なる上記状態4種類につき、【満杯】を1スタック獲得する。最大3スタック獲得可能。不足の場合は端数を切り捨てた分の【満杯】を獲得する）

**堪能**：攻撃または回復を受けると、自身が【満杯】を1スタック獲得する。ターン開始時、自身に【満杯】が10スタック以上ある場合、自身が1ターンの【酔態】状態になる。

**雪解けのダンス**：ターン開始時、【原液】がある場合、【原液】を3スタック獲得する。そうでない場合は【原液】を5スタック獲得する。

**シャーマンのリズム**：攻撃を受けると、【原液】を1スタック失う。ターン終了時、【原液】がある場合、アルティメットを発動する。

**想定外の攻撃**：追加行動時、与ダメージが30%アップする。

**自然な動き**：行動回数+1。アルティメットの発動後、MP+2。

### スペル

**更に尽くす一杯の酒・ランク1**：単体攻撃。160%のリアルダメージを与える。自身が【満杯】状態の場合、【満杯】を1～3スタック消費し、追加で対象にリアルダメージ攻撃を1回与える。この追撃は1回の追加行動とみなされる。消費した【満杯】1スタックにつき、リアルダメージが60%アップする。（【満杯】を1/2/3スタック消費する確率は20%/40%/40%）

**更に尽くす一杯の酒・ランク2**：単体攻撃。240%のリアルダメージを与える。自身が【満杯】状態の場合、【満杯】を1～3スタック消費し、追加で対象にリアルダメージ攻撃を1回与える。この追撃は1回の追加行動とみなされる。消費した【満杯】1スタックにつき、リアルダメージが60%アップする。（【満杯】を1/2/3スタック消費する確率は20%/40%/40%）

**酌中のほろ酔い水・ランク1**：自己チャネル。【満杯】を3スタック、【堪能】を1スタック獲得し、1ターンの【酩酊】状態になる。

**酌中のほろ酔い水・ランク2**：自己チャネル。【満杯】を6スタック、【堪能】を1スタック獲得し、1ターンの【酩酊】状態になる。

### アルティメット

**酒とその他の物語**：範囲攻撃。350%のリアルダメージを与える。敵が3体以下の場合、1体減るごとに、追加で100%のリアルダメージを与える（最大200%まで）。発動前、自身に【満杯】が6スタック以上ある場合、【満杯】を6スタック消費し、この攻撃時の貫通率が100%アップする。自身の【満杯】が6スタック未満の場合、【満杯】を6スタック、【堪能】を2スタック獲得する。

## 状態

- **満杯**：曲娘の次のアタック系スペルが強化される。（スタック可能、解除不可）
- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **シールド**：効果が持続している間、一定ダメージを防ぐ。
- **酔態**：行動後、ランダムな敵にランク1スペル・「更に尽くす一杯の酒」を1回発動して追撃する。
- **原液**：ダメージ軽減+5%、ダメージボーナス+5%。（スタック可能、解除不可）
- **堪能**：【更に尽くす一杯の酒】を発動する時、消費する【満杯】の最大スタック数が1スタック増加し、最小スタック数が1スタック増加する。足りない場合は全ての【満杯】を消費する。（効果発生後、1スタック減少）
- **酩酊**：ターン開始時にそのチャネル状態が継続中の場合、最もHP割合の低い敵にランク1の【更に尽くす一杯の酒】を発動する。この追撃は1回の追加行動にみなされる。（チャネル中は行動不可、アルティメット攻撃を受けた後に解除される）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Jiu Niangzi | 曲娘 | 曲娘 | 曲娘 | 곡랑 |
