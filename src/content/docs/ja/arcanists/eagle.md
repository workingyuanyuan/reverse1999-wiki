---
title: "リトルイーグル"
description: "リトルイーグルは★4の木本源の神秘学家で、リアルダメージを与え、アルティメットはクリティカルを軸にする。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "洞察1のデバフ弱点感知は、リトルイーグルが選んだ対象ではなく攻撃力の最も高い敵にかかり、リトルイーグルが場を離れると解除される。"
lastVerified: 2026-11-22
aliases:
  - "Eagle"
  - "小春雀兒"
  - "小春雀儿"
  - "이글"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Eagle.png"
    url: https://reverse1999.fandom.com/wiki/File:Eagle.png
  - title: "画像ファイル、2023-11-12 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/8/8b/Eagle.png/revision/latest?cb=20231112181055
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
  - title: "Reverse: 1999 Wiki (Fandom)、Eagle、版 92909"
    url: https://reverse1999.fandom.com/wiki/Eagle?oldid=92909
---

![リトルイーグルの全身立ち絵](/art/characters/eagle.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 木 |
| ダメージタイプ | リアル |
| タグ | アタッカー |
| 誕生日 | 7月21日 |
| 共鳴の変調 | [十字型グループ](/ja/systems/resonance/)：通暁、誠実、奇想天外、希望、無我夢中 |
| ゲーム内のおすすめ心相 | [ウォーク・アローン](/ja/psychubes/going-along-alone/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [第六感](/ja/garments/events/)、[周末探险小队](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/eagle/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,197 | 242 | 110 | 77 | 351 |
| 0 | 30 | 1,816 | 368 | 167 | 117 | 351 |
| 1 | 40 | 3,045 | 616 | 280 | 196 | 398 |
| 2 | 50 | 4,540 | 919 | 416 | 292 | 445 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 過ぎし日の懐中時計

**ランク1**：単体攻撃。180%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時のHP吸収率が10%アップし、追加で20%のリアルダメージを与える。

**ランク2**：単体攻撃。270%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時のHP吸収率が10%アップし、追加で30%のリアルダメージを与える。

**ランク3**：単体攻撃。450%のリアルダメージを与える。対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時のHP吸収率が10%アップし、追加で50%のリアルダメージを与える。

### 指の間のレンズ

**ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

**ランク3**：範囲攻撃。敵2体に300%のリアルダメージを与える。またこの攻撃時の貫通率が30%アップする。

## アルティメット：表象と真実の間

単体攻撃。400%のリアルダメージを与える。またこの攻撃時のクリティカル率が40%アップする。クリティカル率の上限を超えた分はクリティカルダメージに変換される。

## 伝承

**洞察 1・トレーニー**：バトル開始時、最も攻撃力の高い敵に【弱点感知】状態を付与する。離脱時、【弱点感知】状態が解除される。

**洞察 2・トレーニーⅡ**：バトル開始時、クリティカルダメージが15%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、木の書の切れ端 ×4、マグネシウムの結晶 ×3、フォーチュンスペル ×2 |
| 2 | 50 | 咬噛銭貨 25,000、木の書の書冊 ×8、謎の骨 ×2、バイトボックス ×2 |

## 塑造

**塑造 1**：**表象と真実の間**によるクリティカル率の上昇効果が70%になる。

**塑造 2**：**過ぎし日の懐中時計**スペルランク1/2/3の時、対象が【ステータス低下】【状態異常】【行動阻害】の場合、追加で与えるリアルダメージがそれぞれ40/60/100%にアップする。

**塑造 3**：**指の間のレンズ**による貫通率の上昇効果が40%になる。

**塑造 4**：**表象と真実の間**によるクリティカル率の上昇効果が100%になる。

**塑造 5**：**過ぎし日の懐中時計**の対象が【ステータス低下】【状態異常】【行動阻害】の場合、この攻撃時のHP吸収率上昇効果が20%になる。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **弱点感知**：リアル防御力-20%、クリティカル防御力-20%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Eagle | 小春雀儿 | 小春雀兒 | リトルイーグル | 이글 |
