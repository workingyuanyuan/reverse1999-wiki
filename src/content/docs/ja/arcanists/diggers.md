---
title: "ディガー"
description: "ディガーは★5の木本源の神秘学家で、メンタルダメージを与え、悪夢で敵1体を眠らせる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アルティメットの悪夢は1ターン続き、対象がすでにステータス低下、状態異常、行動阻害のいずれかを受けていれば2ターン続く。どの攻撃でも目覚める。"
lastVerified: 2026-11-22
aliases:
  - "Diggers"
  - "挖掘藝術"
  - "挖掘艺术"
  - "디거스"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Diggers.png"
    url: https://reverse1999.fandom.com/wiki/File:Diggers.png
  - title: "画像ファイル、2023-11-18 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/7/7c/Diggers.png/revision/latest?cb=20231118201945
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
  - title: "Reverse: 1999 Wiki (Fandom)、Diggers、版 84979"
    url: https://reverse1999.fandom.com/wiki/Diggers?oldid=84979
---

![ディガーの全身立ち絵](/art/characters/diggers.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 木 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、行動阻害 |
| 誕生日 | 2月15日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [知られざる芸術](/ja/psychubes/the-loner/) |
| 中国本土版の実装 | 2023-07-06 |
| グローバル版の実装 | 2023-11-23 |
| コスチューム | [第三の仮説](/ja/garments/store/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/diggers/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 235 | 110 | 122 | 203 |
| 0 | 30 | 2,097 | 356 | 168 | 185 | 203 |
| 1 | 40 | 3,515 | 596 | 280 | 310 | 230 |
| 2 | 50 | 5,242 | 889 | 417 | 462 | 257 |
| 3 | 60 | 6,167 | 1,046 | 490 | 543 | 284 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 平和至上

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。200%のメンタルダメージを与え、さらに対象に【虚弱】を1スタック付与する。

**ランク3**：単体攻撃。400%のメンタルダメージを与え、さらに対象に【虚弱】を1スタック付与する。

### バブル主義

**ランク1**：範囲デバフ。2ターンの間、敵全員のリアル防御力とメンタル防御力を15%ダウンさせる。

**ランク2**：範囲デバフ。2ターンの間、敵全員のリアル防御力とメンタル防御力を15%ダウンさせる。またメインターゲットに1ターンの【恐怖】状態を付与する。

**ランク3**：範囲デバフ。2ターンの間、敵全員のリアル防御力とメンタル防御力を15%ダウンさせる。またメインターゲットに2ターンの【恐怖】状態を付与する。

## アルティメット：目を閉じればドリーム

単体攻撃。450%のメンタルダメージを与え、1ターンの【悪夢】状態を付与する。対象が【ステータス低下】【状態異常】【行動阻害】の場合、その状態が2ターンになる。

## 伝承

**洞察 1・素晴らしいデモ**：バトル開始時、3ターンの間、ディガーに自身の最大HP×33%分のシールドを付与する。（最大1回まで発動）

**洞察 2・素晴らしいデモⅡ**：バトル開始時、与ダメージが8%アップする。

**洞察 3・素晴らしいデモⅢ**：バトル開始時、3ターンの間、味方にディガーの最大HP×33%分のシールドを付与する。（最大1回まで発動）

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、木の書の切れ端 ×6、スイープスペル ×5、ソリドゥス金貨 ×3 |
| 2 | 50 | 咬噛銭貨 30,000、木の書の書冊 ×8、リキッドテラー ×5、塩漬けマンドレイク ×2 |
| 3 | 60 | 咬噛銭貨 120,000、木の書の全集 ×12、幼いドラゴンの骨格標本 ×5、黄金の羊毛 ×2 |

## 塑造

**塑造 1**：**目を閉じればドリーム**の与えるメンタルダメージが500%にアップする。

**塑造 2**：**平和至上**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/230/450%にアップする。

**塑造 3**：**目を閉じればドリーム**の与えるメンタルダメージが550%にアップする。

**塑造 4**：**平和至上**スペルランク2/3の時、追加で対象に【虚弱】を1スタック付与する。

**塑造 5**：**目を閉じればドリーム**の与えるメンタルダメージが600%にアップする。

## 状態

- **虚弱**：攻撃する時、ダメージボーナス-25%。（発動すると1スタック減少）
- **恐怖**：ターン終了時、MP-1。
- **悪夢**：行動不能。いずれかのダメージを受けると解除される。
- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Diggers | 挖掘艺术 | 挖掘藝術 | ディガー | 디거스 |
