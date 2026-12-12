---
title: "ジェイミー"
description: "ジェイミーは★5の星本源の神秘学家で、リアルダメージを与え、クリティカルを軸に火力を伸ばす。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "洞察1によるクリティカル率とクリティカルダメージの上昇はアルティメットの発動後にのみ発生し、2ターン続く。"
lastVerified: 2026-11-22
aliases:
  - "Blonney"
  - "金蜜兒"
  - "金蜜儿"
  - "블로니"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Blonney.png"
    url: https://reverse1999.fandom.com/wiki/File:Blonney.png
  - title: "画像ファイル、2023-10-22 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/6/65/Blonney.png/revision/latest?cb=20231022041424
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
  - title: "Reverse: 1999 Wiki (Fandom)、Blonney、版 84961"
    url: https://reverse1999.fandom.com/wiki/Blonney?oldid=84961
---

![ジェイミーの全身立ち絵](/art/characters/blonney.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 星 |
| ダメージタイプ | リアル |
| タグ | アタッカー、サポート |
| 誕生日 | 7月22日 |
| 共鳴の変調 | [十字型グループ](/ja/systems/resonance/)：通暁、誠実、奇想天外、希望、無我夢中 |
| ゲーム内のおすすめ心相 | [生気に満ちた物語](/ja/psychubes/spinning-yarns/) |
| 中国本土版の実装 | 2023-07-27 |
| グローバル版の実装 | 2023-12-07 |
| コスチューム | [ジャッロ・ミル](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/blonney/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,354 | 235 | 109 | 103 | 331 |
| 0 | 30 | 2,055 | 356 | 166 | 157 | 331 |
| 1 | 40 | 3,445 | 596 | 277 | 262 | 375 |
| 2 | 50 | 5,137 | 889 | 413 | 391 | 419 |
| 3 | 60 | 6,043 | 1,046 | 486 | 459 | 463 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 狂気のウサギ

**ランク1**：単体攻撃。160%のリアルダメージを与える。またこの攻撃時のクリティカル率とクリティカルダメージが25%アップする。

**ランク2**：単体攻撃。240%のリアルダメージを与える。またこの攻撃時のクリティカル率とクリティカルダメージが25%アップする。

**ランク3**：単体攻撃。400%のリアルダメージを与える。またこの攻撃時のクリティカル率とクリティカルダメージが25%アップする。

### チェーン「ソウ」

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。250%のリアルダメージを与える。攻撃後、対象に1ターンの【朦朧】を1スタック付与する。

**ランク3**：単体攻撃。450%のリアルダメージを与える。攻撃後、対象に1ターンの【朦朧】を1スタック付与する。

## アルティメット：ピンクしぶきの映画

範囲攻撃。敵全員に250%のリアルダメージを与える。またこの攻撃時のクリティカル率が20%アップする。

## 伝承

**洞察 1・モンスターデザイナー**：アルティメットの発動後、2ターンの間、自身のクリティカル率とクリティカルダメージが20%アップする。

**洞察 2・モンスターデザイナーⅡ**：バトル開始時、クリティカルダメージが15%アップする。

**洞察 3・モンスターデザイナーⅢ**：アルティメットの発動後、追加で自身のクリティカル率とクリティカルダメージが10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、星の書の切れ端 ×6、シルバーオール ×5、リキッドテラー ×3 |
| 2 | 50 | 咬噛銭貨 30,000、星の書の書冊 ×8、精製マグネシウム ×4、ダブルヘッズスケルトン ×3 |
| 3 | 60 | 咬噛銭貨 120,000、星の書の全集 ×12、シルバーバレット ×5、善悪の知識の実 ×2 |

## 塑造

**塑造 1**：**ピンクしぶきの映画**によるクリティカル率の上昇効果が30%になる。

**塑造 2**：**狂気のウサギ**スペルランク1/2/3の時、この攻撃時のクリティカル率とクリティカルダメージの上昇効果が30%になる。

**塑造 3**：**ピンクしぶきの映画**の与えるリアルダメージが300%にアップする。

**塑造 4**：**チェーン「ソウ**」スペルランク1/2/3の時、与えるリアルダメージがそれぞれ220/280/500%にアップする。

**塑造 5**：**ピンクしぶきの映画**によるクリティカル率の上昇効果が40%になる。

## 状態

- **朦朧**：クリティカル耐性率-25%。（スタック可。各スタックの持続時間は単独で計算される）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Blonney | 金蜜儿 | 金蜜兒 | ジェイミー | 블로니 |
