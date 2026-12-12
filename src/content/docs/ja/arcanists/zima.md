---
title: "ズィマー"
description: "ズィマーは★4の木本源の神秘学家で、メンタルダメージを与え、味方の与ダメージを上げ、敵を沈黙と封印で抑える。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "雀が沈黙を与えるのはランク2からで、ランク1ではメンタルダメージ 200% の攻撃にすぎない。"
lastVerified: 2026-11-22
aliases:
  - "Зима"
  - "冬"
  - "겨울"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Зима.png"
    url: https://reverse1999.fandom.com/wiki/File:%D0%97%D0%B8%D0%BC%D0%B0.png
  - title: "画像ファイル、2023-11-01 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c1/%D0%97%D0%B8%D0%BC%D0%B0.png/revision/latest?cb=20231101140844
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
  - title: "Reverse: 1999 Wiki (Fandom)、Зима、版 88282"
    url: https://reverse1999.fandom.com/wiki/Зима?oldid=88282
---

![ズィマーの全身立ち絵](/art/characters/zima.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 木 |
| ダメージタイプ | メンタル |
| タグ | サポート、行動阻害 |
| 誕生日 | 4月28日 |
| 共鳴の変調 | [T字型グループ](/ja/systems/resonance/)：通暁、誠実、亢奮、鼓舞、一意専心 |
| ゲーム内のおすすめ心相 | [美しい新世界](/ja/psychubes/brave-new-world/)、[ホップスコッチ](/ja/psychubes/hopscotch/)、[二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [山中の一日](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/zima/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,263 | 242 | 106 | 106 | 175 |
| 0 | 30 | 1,917 | 368 | 161 | 161 | 175 |
| 1 | 40 | 3,214 | 616 | 269 | 269 | 198 |
| 2 | 50 | 4,793 | 919 | 401 | 401 | 221 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 雀

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。200%のメンタルダメージを与える。命中時、対象に1ターンの【沈黙】状態を付与する。

**ランク3**：単体攻撃。300%のメンタルダメージを与える。命中時、対象に2ターンの【沈黙】状態を付与する。

### 紙

**ランク1**：範囲バフ。2ターンの間、味方全員の与ダメージが15%アップし、再生率が15%アップする。

**ランク2**：範囲バフ。2ターンの間、味方全員の与ダメージが20%アップし、再生率が20%アップする。

**ランク3**：範囲バフ。3ターンの間、味方全員の与ダメージが25%アップし、再生率が25%アップする。

## アルティメット：詩、遠島、風

範囲攻撃。敵全員に250%のメンタルダメージを与える。命中時、メインターゲットに2ターンの【封印】状態を付与する。

## 伝承

**洞察 1・島**：攻撃する時、自身のHPが50%以上の場合、貫通率が10%アップする。攻撃を受けた時、自身のHPが50%以下の場合、被ダメージが10%ダウンする。

**洞察 2・島Ⅱ**：バトル開始時、与ダメージが8%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、木の書の切れ端 ×4、砕けた骨 ×2、リキッドテラー ×2 |
| 2 | 50 | 咬噛銭貨 25,000、木の書の書冊 ×8、粗末なシルバーインゴット ×5、塩漬けマンドレイク ×2 |

## 塑造

**塑造 1**：**詩、遠島、風**の与えるメンタルダメージが280%にアップする。

**塑造 2**：**雀**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/230/350%にアップする。

**塑造 3**：**紙**スペルランク1/2/3の時、付与した再生率の上昇効果が20/25/30%になる。

**塑造 4**：**詩、遠島、風**の与えるメンタルダメージが310%にアップする。

**塑造 5**：**詩、遠島、風**の与えるメンタルダメージが350%にアップする。

## 状態

- **沈黙**：バフ・デバフ・ヒール・カウンター系スペルが使用できない。
- **封印**：アルティメットが使用不能。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Зима | 冬 | 冬 | ズィマー | 겨울 |
