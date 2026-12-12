---
title: "モントリヒト"
description: "モントリヒトは★4の岩本源の神秘学家で、敵2体にリアルダメージを与え、シルバーバレットを装填する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "一発の銀弾は残りHPが 50% を超える対象に、ブランディッシュは 50% 未満の対象にのみ追加ダメージを与え、塑造でその境目は 40% と 60% に移る。"
lastVerified: 2026-11-22
aliases:
  - "Mondlicht"
  - "紅斗篷"
  - "红斗篷"
  - "빨간 망토"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Mondlicht.png"
    url: https://reverse1999.fandom.com/wiki/File:Mondlicht.png
  - title: "画像ファイル、2023-11-04 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/3/3b/Mondlicht.png/revision/latest?cb=20231104185712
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
  - title: "Reverse: 1999 Wiki (Fandom)、Mondlicht、版 88285"
    url: https://reverse1999.fandom.com/wiki/Mondlicht?oldid=88285
---

![モントリヒトの全身立ち絵](/art/characters/mondlicht.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★4 |
| 本源 | 岩 |
| ダメージタイプ | リアル |
| タグ | アタッカー、バレット |
| 誕生日 | 1月1日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [娯楽至上](/ja/psychubes/luxurious-leisure/)、[必要な記録](/ja/psychubes/his-bounden-duty/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [銀のバレル](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/mondlicht/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,237 | 242 | 99 | 121 | 150 |
| 0 | 30 | 1,877 | 368 | 150 | 184 | 150 |
| 1 | 40 | 3,146 | 616 | 252 | 308 | 170 |
| 2 | 50 | 4,691 | 919 | 376 | 459 | 190 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 一発の銀弾

**ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で50%のリアルダメージを与える。

**ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で75%のリアルダメージを与える。

**ランク3**：範囲攻撃。敵2体に300%のリアルダメージを与える。対象の残りHPが50%以上の場合、追加で125%のリアルダメージを与える。

### ブランディッシュ

**ランク1**：範囲攻撃。敵2体に120%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で50%のリアルダメージを与える。

**ランク2**：範囲攻撃。敵2体に180%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で75%のリアルダメージを与える。

**ランク3**：範囲攻撃。敵2体に300%のリアルダメージを与える。対象の残りHPが50%以下の場合、追加で125%のリアルダメージを与える。

## アルティメット：わるいオオカミよりも恐怖

単体攻撃。450%のリアルダメージを与える。また与えたダメージ×50%分のHPを回復する。

## 伝承

**洞察 1・ハンターの本能**：バトル開始及び3ターンごとに、【シルバーバレット】を1個獲得する。

**洞察 2・ハンターの本能Ⅱ**：バトル開始時、攻撃力が5%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 8,000、岩の書の切れ端 ×4、マグネシウムの結晶 ×3、フォーチュンスペル ×2 |
| 2 | 50 | 咬噛銭貨 25,000、岩の書の書冊 ×8、謎の骨 ×2、バイトボックス ×2 |

## 塑造

**塑造 1**：**わるいオオカミよりも恐怖**の与えるリアルダメージが500%にアップする。

**塑造 2**：**一発の銀弾**の追加リアルダメージの発動条件が対象のHP40%以上に変わる。

**塑造 3**：**ブランディッシュ**の追加リアルダメージの発動条件が対象のHP60%以下に変わる。

**塑造 4**：**わるいオオカミよりも恐怖**の与えるリアルダメージが550%にアップする。

**塑造 5**：**わるいオオカミよりも恐怖**の与えるリアルダメージが600%にアップする。

## 状態

- **シルバーバレット**：攻撃後、3ターンの間、メインターゲットのリアル防御力を20%ダウンさせる。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Mondlicht | 红斗篷 | 紅斗篷 | モントリヒト | 빨간 망토 |
