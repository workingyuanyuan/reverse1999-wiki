---
title: "レイビーズ"
description: "レイビーズは★4の木本源の神秘学家で、リアルダメージを与え、攻撃したすべての対象を中毒にする。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "スペルの狂犬症が追加ダメージを与えるのは、対象がステータス低下、状態異常、行動阻害のいずれかを受けているときだけである。"
lastVerified: 2026-11-22
aliases:
  - "Rabies"
  - "愛寵"
  - "爱宠"
  - "레이비스"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Rabies.png"
    url: https://reverse1999.fandom.com/wiki/File:Rabies.png
  - title: "画像ファイル、2023-05-22 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/5/55/Rabies.png/revision/latest?cb=20230522023209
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
  - title: "Reverse: 1999 Wiki (Fandom)、Rabies、版 88270"
    url: https://reverse1999.fandom.com/wiki/Rabies?oldid=88270
---

![レイビーズの全身立ち絵](/art/characters/rabies.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 木 |
| ダメージタイプ | リアル |
| タグ | アタッカー、中毒 |
| 誕生日 | 12月14日 |
| 共鳴の変調 | [T字型グループ](/ja/systems/resonance/)：通暁、誠実、亢奮、鼓舞、一意専心 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [宇宙紀行](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/rabies/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,529 | 220 | 99 | 99 | 200 |
| 0 | 30 | 2,321 | 334 | 150 | 150 | 200 |
| 1 | 40 | 3,890 | 560 | 252 | 252 | 226 |
| 2 | 50 | 5,801 | 835 | 376 | 376 | 252 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 狂犬症

**ランク1**：単体攻撃。180%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で40%のリアルダメージを与える。

**ランク2**：単体攻撃。270%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で60%のリアルダメージを与える。

**ランク3**：単体攻撃。450%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で100%のリアルダメージを与える。

### 畑からの物音

**ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で50%のリアルダメージを与える。

**ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で75%のリアルダメージを与える。

**ランク3**：範囲攻撃。敵2体に300%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で125%のリアルダメージを与える。

## アルティメット：献身的なかかし医者

範囲攻撃。敵全員に250%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

## 伝承

**洞察 1・後遺症**：攻撃後、対象に1ターンの【中毒】状態を付与し、ターン終了時にレイビーズの攻撃力×30%分のジェネシスダメージを与える。

**洞察 2・後遺症Ⅱ**：バトル開始時、攻撃力が5%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、木の書の切れ端 ×4、シルバーオール ×4、精製マグネシウム ×2 |
| 2 | 50 | 咬噛銭貨 25,000、木の書の書冊 ×8、フォーチュンスペル ×5、ダブルヘッズスケルトン ×2 |

## 塑造

**塑造 1**：**献身的なかかし医者**の与えるリアルダメージが300%にアップする。

**塑造 2**：**狂犬症**スペルランク1/2/3の時、対象が【ステータス低下】【状態異常】【行動阻害】の場合、与えるリアルダメージがそれぞれ65/95/160%にアップする。

**塑造 3**：**献身的なかかし医者**攻撃時の貫通率上昇効果が40%になる。

**塑造 4**：**畑からの物音**の追加リアルダメージの発動条件が対象のHP40%以上に変わる。

**塑造 5**：**献身的なかかし医者**攻撃時の貫通率上昇効果が50%になる。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **中毒**：ターン終了時、発動者の攻撃力に基づいたジェネシスダメージを受ける。（スタック可）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Rabies | 爱宠 | 愛寵 | レイビーズ | 레이비스 |
