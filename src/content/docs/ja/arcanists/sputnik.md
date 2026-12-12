---
title: "スプートニク"
description: "スプートニクは★3の星本源の神秘学家で、メンタルダメージを与え、カウンターでモキシーを削り、武装解除と沈黙を付与する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "公転慣性の追加ダメージにはスプートニクのHPが 50% より高いことが必要で、塑造2で 40%、塑造4で 30% に下がる。"
lastVerified: 2026-11-22
aliases:
  - "Sputnik"
  - "斯普特尼克"
  - "스푸트니크"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Sputnik.png"
    url: https://reverse1999.fandom.com/wiki/File:Sputnik.png
  - title: "画像ファイル、2023-11-11 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/7/7a/Sputnik.png/revision/latest?cb=20231111012045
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
  - title: "Reverse: 1999 Wiki (Fandom)、Sputnik、版 88268"
    url: https://reverse1999.fandom.com/wiki/Sputnik?oldid=88268
---

![スプートニクの全身立ち絵](/art/characters/sputnik.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 星 |
| ダメージタイプ | メンタル |
| タグ | アタッカー、行動阻害 |
| 誕生日 | 10月4日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [うっき、うっきき？！](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/sputnik/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,473 | 200 | 100 | 130 | 162 |
| 0 | 30 | 2,236 | 304 | 152 | 198 | 162 |
| 1 | 40 | 3,748 | 508 | 255 | 331 | 183 |
| 2 | 50 | 5,588 | 758 | 379 | 494 | 204 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 公転慣性

**ランク1**：単体攻撃。160%のメンタルダメージを与える。自身の残りHPが50%以上の場合、追加で60%のメンタルダメージを与える。

**ランク2**：単体攻撃。240%のメンタルダメージを与える。自身の残りHPが50%以上の場合、追加で90%のメンタルダメージを与える。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。自身の残りHPが50%以上の場合、追加で150%のメンタルダメージを与える。

### 沈黙観測

**ランク1**：自己カウンター。2ターンの間、攻撃を受けると、その攻撃者のMPを1減らす。

**ランク2**：自己カウンター。3ターンの間、攻撃を受けると、その攻撃者のMPを1減らす。

**ランク3**：自己カウンター。3ターンの間、攻撃を受けると、その攻撃者のMPを1減らし、自身のMPが1増える。

## アルティメット：秘密保持義務を負う者

単体攻撃。350%のメンタルダメージを与える。命中時、対象に2ターンの【武装解除】【沈黙】状態を付与する。

## 伝承

**洞察 1・リターン・ホーム**：自身が【カウンター】状態の時、被ダメージが30%ダウンする。

**洞察 2・リターン・ホームⅡ**：バトル開始時、与ダメージが8%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、星の書の切れ端 ×2、スイープスペル ×2 |
| 2 | 50 | 咬噛銭貨 20,000、星の書の書冊 ×4、リキッドテラー ×2、ハロウドシルバーインゴット ×2 |

## 塑造

**塑造 1**：**秘密保持義務を負う者**の与えるメンタルダメージが400%にアップする。

**塑造 2**：**公転慣性**の追加メンタルダメージの発動条件が自身のHP40%以上に変わる。

**塑造 3**：**秘密保持義務を負う者**の与えるメンタルダメージが450%にアップする。

**塑造 4**：**公転慣性**の追加メンタルダメージの発動条件が自身のHP30%以上に変わる。

**塑造 5**：**秘密保持義務を負う者**の与えるメンタルダメージが500%にアップする。

## 状態

- **武装解除**：アタック系スペルが使用できない。
- **沈黙**：バフ・デバフ・ヒール・カウンター系スペルが使用できない。
- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Sputnik | 斯普特尼克 | 斯普特尼克 | スプートニク | 스푸트니크 |
