---
title: "チャーリー"
description: "チャーリーは★5の星本源の神秘学家で、単体にメンタルダメージを与え、敵全員のバフを解除する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "2つの攻撃スペルは追加ダメージの条件が異なる。雷を与えよう！は自身がステータス上昇か状態強化を持つとき、嵐を授けよう！はHPが 50% 未満（塑造3で 80% 未満）のときに発動する。"
lastVerified: 2026-11-22
aliases:
  - "Charlie"
  - "夏利"
  - "찰리"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Charlie.png"
    url: https://reverse1999.fandom.com/wiki/File:Charlie.png
  - title: "画像ファイル、2023-10-21 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/c/c9/Charlie.png/revision/latest?cb=20231021215215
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
  - title: "Reverse: 1999 Wiki (Fandom)、Charlie、版 84966"
    url: https://reverse1999.fandom.com/wiki/Charlie?oldid=84966
---

![チャーリーの全身立ち絵](/art/characters/charlie.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 星 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、バフ解除 |
| 誕生日 | 4月23日 |
| 共鳴の変調 | [T字型グループ](/ja/systems/resonance/)：通暁、誠実、亢奮、鼓舞、一意専心 |
| ゲーム内のおすすめ心相 | [サティスファイド・イーター](/ja/psychubes/a-satisfied-eater/)、[万雷の拍手](/ja/psychubes/thunderous-applause/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [鏡の中の幕間](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/charlie/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,312 | 264 | 109 | 92 | 129 |
| 0 | 30 | 1,992 | 401 | 166 | 140 | 129 |
| 1 | 40 | 3,339 | 673 | 277 | 234 | 146 |
| 2 | 50 | 4,979 | 1,003 | 413 | 348 | 163 |
| 3 | 60 | 5,857 | 1,179 | 486 | 410 | 180 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 雷を与えよう！

**ランク1**：単体攻撃。180%のメンタルダメージを与える。自身が【ステータス上昇】【状態強化】の場合、追加で40%のメンタルダメージを与える。

**ランク2**：単体攻撃。270%のメンタルダメージを与える。自身が【ステータス上昇】【状態強化】の場合、追加で60%のメンタルダメージを与える。

**ランク3**：単体攻撃。450%のメンタルダメージを与える。自身が【ステータス上昇】【状態強化】の場合、追加で100%のメンタルダメージを与える。

### 嵐を授けよう！

**ランク1**：単体攻撃。180%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で60%のメンタルダメージを与える。

**ランク2**：単体攻撃。270%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で90%のメンタルダメージを与える。

**ランク3**：単体攻撃。450%のメンタルダメージを与える。自身の残りHPが50%以下の場合、追加で150%のメンタルダメージを与える。

## アルティメット：私、ステージに一人立つ

範囲攻撃。敵全員の全ての【ステータス上昇】【状態強化】【カウンター】状態を解除し、300%のメンタルダメージを与える。

## 伝承

**洞察 1・劇団長**：ターン開始時、自身のHPが50%以下の場合、1ターンの間、被ダメージが20%ダウンし、クリティカル防御力が20%アップする。

**洞察 2・劇団長Ⅱ**：バトル開始時、攻撃力が5%アップする。

**洞察 3・劇団長Ⅲ**：ターン開始時、自身のHPが50%以上の場合、1ターンの間、与ダメージが20%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、星の書の切れ端 ×6、スイープスペル ×5、ソリドゥス金貨 ×3 |
| 2 | 50 | 咬噛銭貨 30,000、星の書の書冊 ×8、リキッドテラー ×5、塩漬けマンドレイク ×2 |
| 3 | 60 | 咬噛銭貨 120,000、星の書の全集 ×12、幼いドラゴンの骨格標本 ×5、黄金の羊毛 ×2 |

## 塑造

**塑造 1**：**私、ステージに一人立つ**の与えるメンタルダメージが350%にアップする。

**塑造 2**：**雷を与えよう**！スペルランク1/2/3の時、与える追加メンタルダメージがそれぞれ60/90/150%にアップする。

**塑造 3**：**嵐を授けよう**！の追加メンタルダメージの発動条件が自身のHP80%以下に変わる。

**塑造 4**：**私、ステージに一人立つ**の与えるメンタルダメージが425%にアップする。

**塑造 5**：**私、ステージに一人立つ**の与えるメンタルダメージが500%にアップする。

## 状態

- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Charlie | 夏利 | 夏利 | チャーリー | 찰리 |
