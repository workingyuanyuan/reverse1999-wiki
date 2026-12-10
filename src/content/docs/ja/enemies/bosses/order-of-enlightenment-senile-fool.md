---
title: "イルミナシオン・愚か者の老人"
description: "イルミナシオン・愚か者の老人は明晰域に登場する岩本源のボスで、リアルダメージを与える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。"
lastVerified: 2026-12-09
aliases:
  - "Order of Enlightenment · Senile Fool"
  - "啟明會·癡人老者"
  - "启明会·痴人老者"
  - "계명회·어리석은 노인"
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
| 本源 | 岩 |
| ダメージタイプ | リアル |
| 登場する章 | [明晰域](/ja/enemies/lucidscape/) |

## ステージ

| ステージ | モード | レベル | HP |
| --- | --- | --- | --- |
| 第12期 EX-3・バトル2 | 明晰域 | 洞察3 Lv.20 | 506,406 |

## 紹介

> イルミナシオンの信者、神秘術に夢中する危険な老人。
>
> 禁忌への執着が彼の生きる希望となり、信仰がその老いた体に新たな活力を与えている。

## スキル

### パッシブ

**慟哭する者**：攻撃時、いずれかの対象が【状態異常】の場合、攻撃後、自身が【強固】を1スタック獲得する。（最大5回まで発動）

**敬う者**：攻撃の命中時、対象にランダムで、2ターンの【デバフの集合】の効果を1種類付与する。

### スペル

**一回の告解・ランク1**：自己カウンター。1ターンの間、【挑発】状態になり、被ダメージが40%ダウンする。

**一回の告解・ランク2**：自己カウンター。2ターンの間、【挑発】状態になり、被ダメージが40%ダウンする。

**一言の忠告・ランク1**：単体攻撃。180%のリアルダメージを与える。命中時、対象に【状態異常】が3つ以上ある場合、追加で【虚弱】を1スタック付与する。

**一言の忠告・ランク2**：単体攻撃。220%のリアルダメージを与える。命中時、対象に【状態異常】が3つ以上ある場合、追加で【虚弱】を1スタック付与する。

### アルティメット

**燃え盛る信心**：範囲攻撃。敵全員に150%のリアルダメージを与える。命中時、対象に【虚弱】を2スタック付与する。攻撃後、いずれかの対象のHPが80%未満の場合、追加で1回発動する。

## 状態

- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **デバフの集合**：合計6種類の効果がある：クリティカル防御力-30%、リアル防御力-20%、メンタル防御力-20%、【盲目】、【ミスエイム】、【裂傷Ⅰ】。（未所持の効果が優先付与される）
- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **虚弱**：攻撃する時、ダメージボーナス-25%。（発動すると1スタック減少）
- **盲目**：単体攻撃時、ダメージボーナス-30%。
- **ミスエイム**：範囲攻撃時、ダメージボーナス-30%。
- **裂傷Ⅰ**：攻撃を受けた時、追加で発動者の攻撃力×20%分のジェネシスダメージを受ける。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Order of Enlightenment · Senile Fool | 启明会·痴人老者 | 啟明會·癡人老者 | イルミナシオン・愚か者の老人 | 계명회·어리석은 노인 |
