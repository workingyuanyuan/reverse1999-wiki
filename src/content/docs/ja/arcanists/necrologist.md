---
title: "ネクロ・ロギスト"
description: "ネクロ・ロギストは★5の岩本源の神秘学家で、メンタルダメージを与え、敵のバフを消し、味方を生き残らせる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アルティメットが祈りと与ダメージを与えるのはほかの味方だけである。ネクロ・ロギスト自身の祈りは、洞察1によりバトル開始時に1回だけ得られる。"
lastVerified: 2026-11-22
aliases:
  - "Necrologist"
  - "訃告人"
  - "讣告人"
  - "네크롤로지스트"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Necrologist.png"
    url: https://reverse1999.fandom.com/wiki/File:Necrologist.png
  - title: "画像ファイル、2023-10-30 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/ec/Necrologist.png/revision/latest?cb=20231030211921
sources:
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：キャラクターとスキルのテーブル"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/tree/7308a19ec644c60fd539034c9815cfaa23237dda/data/json
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：英語テキスト"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/7308a19ec644c60fd539034c9815cfaa23237dda/data/configs/language/language_en.json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：character.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character.json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：character_level.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_level.json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：character_rank.json"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/json/character_rank.json
  - title: "re1999-data、中国本土版クライアント 113.0.1422：SkillConfig.lua（レベルと洞察ごとのステータス）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/config/SkillConfig.lua
  - title: "re1999-data、中国本土版クライアント 113.0.1422：HeroMo.lua（ステータス画面の基礎値）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/ab87bfc0e9855eca7075599a1adb667584afdd99/data/lua/modules/logic/character/model/HeroMo.lua
  - title: "Reverse: 1999 Wiki (Fandom)、Necrologist、版 85035"
    url: https://reverse1999.fandom.com/wiki/Necrologist?oldid=85035
---

![ネクロ・ロギストの全身立ち絵](/art/characters/necrologist.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 岩 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、バフ解除 |
| 誕生日 | 11月2日 |
| 共鳴の変調 | [T字型グループ](/ja/systems/resonance/)：通暁、誠実、亢奮、鼓舞、一意専心 |
| ゲーム内のおすすめ心相 | [二度目の人生](/ja/psychubes/her-second-life/)、[色褪せたエピタフ](/ja/psychubes/faded-epitaphs/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [帰らぬ旅](/ja/garments/store/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/necrologist/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,326 | 244 | 92 | 129 | 254 |
| 0 | 30 | 2,013 | 370 | 140 | 195 | 254 |
| 1 | 40 | 3,374 | 620 | 234 | 327 | 288 |
| 2 | 50 | 5,031 | 924 | 348 | 488 | 322 |
| 3 | 60 | 5,919 | 1,086 | 410 | 574 | 356 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 悔いのないお別れ

**ランク1**：単体攻撃。160%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク2**：単体攻撃。240%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。またこの攻撃時の貫通率が30%アップする。

### 棺と共にゆこう

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。250%のメンタルダメージを与え、さらに対象の全ての【ステータス上昇】【状態強化】を解除する。

**ランク3**：単体攻撃。450%のメンタルダメージを与え、さらに対象の全ての【ステータス上昇】【状態強化】を解除する。

## アルティメット：死者たちのささやき

範囲バフ。3ターンの間、味方に【祈り】を1スタック付与し、与ダメージが30%アップする。対象がすでに【祈り】状態の場合、即座に発動者の攻撃力×100%分のHPを回復する。

## 伝承

**洞察 1・ブラックアイリス**：バトル開始時、【祈り】状態になる。（最大1回まで発動）

**洞察 2・ブラックアイリスⅡ**：バトル開始時、与ダメージが8%アップする。

**洞察 3・ブラックアイリスⅢ**：味方の【祈り】状態が消えるごとに、自身の攻撃力×50%分のHPを回復する。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、岩の書の切れ端 ×6、シルバーオール ×5、フォーチュンスペル ×4 |
| 2 | 50 | 咬噛銭貨 30,000、岩の書の書冊 ×8、ソリドゥス金貨 ×3、バイトボックス ×2 |
| 3 | 60 | 咬噛銭貨 120,000、岩の書の全集 ×12、腐らない猿の手 ×5、ミスティルテイン ×2 |

## 塑造

**塑造 1**：**死者たちのささやき**が味方に付与する与ダメージ上昇効果は40%になる。

**塑造 2**：**悔いのないお別れ**による貫通率の上昇効果が40%になる。

**塑造 3**：**死者たちのささやき**発動後、対象が既に【祈り】にかかっている時、HP回復量が発動者の攻撃力×150%分にアップする。

**塑造 4**：**棺と共にゆこう**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/280/500%にアップする。

**塑造 5**：**死者たちのささやき**が味方に付与する与ダメージ上昇効果は50%になる。

## 状態

- **祈り**：HPが0になる攻撃を受けても踏み止まり、発動者の攻撃力×100%分のHPを回復する。（発動すると消える、スタック不可）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Necrologist | 讣告人 | 訃告人 | ネクロ・ロギスト | 네크롤로지스트 |

## 版による違い

- 洞察 3：グローバル版の英語テキストでは祈りが解除（dispelled）されたときに回復する。中国語・日本語・韓国語のテキストでは祈りが消えたときに回復する。
