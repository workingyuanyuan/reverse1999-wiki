---
title: "メディスンポケット"
description: "メディスンポケットは狂想を持つ★6の獣本源の神秘学家で、メンタルダメージを与え、味方全体を回復し敵を気絶させる。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "狂想はHPを代償に強化する仕組みで、レベル2以降は自身の現在HPを消費し、レベル3では錬金容器のたびに味方全員の現在HPを 10% 消費する。"
lastVerified: 2026-11-22
aliases:
  - "Medicine Pocket"
  - "兔毛手袋"
  - "메디슨 포켓"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Medicine Pocket.png"
    url: https://reverse1999.fandom.com/wiki/File:Medicine_Pocket.png
  - title: "画像ファイル、2023-10-25 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/fd/Medicine_Pocket.png/revision/latest?cb=20231025005710
sources:
  - title: "re1999-data-global、グローバル版クライアント 111.0.1077：キャラクター、スキル、狂想のテーブル"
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
  - title: "Reverse: 1999 Wiki (Fandom)、Medicine Pocket、版 88067"
    url: https://reverse1999.fandom.com/wiki/Medicine_Pocket?oldid=88067
---

![メディスンポケットの全身立ち絵](/art/characters/medicine-pocket.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★6 |
| 本源 | 獣 |
| ダメージタイプ | メンタル |
| タグ | 回復、サポート、行動阻害 |
| 誕生日 | 11月24日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [貝殻のひび割れ](/ja/psychubes/cracks-in-the-shell/)、[懐かしい歌、新しいメロディー](/ja/psychubes/melodies-old-and-new/)、[自業自得](/ja/psychubes/you-deserve-it/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [宇宙のポートレーター](/ja/garments/store/)、[永遠は短し](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/medicine-pocket/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,508 | 241 | 126 | 126 | 273 |
| 0 | 30 | 2,289 | 367 | 191 | 191 | 273 |
| 1 | 40 | 3,837 | 614 | 319 | 319 | 309 |
| 2 | 50 | 5,722 | 916 | 475 | 475 | 345 |
| 3 | 60 | 6,732 | 1,077 | 559 | 559 | 381 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 固有慣習

**ランク1**：単体攻撃。150%のメンタルダメージを与える。命中時、1ターンの間、対象の被ダメージを20%アップさせる。

**ランク2**：単体攻撃。250%のメンタルダメージを与える。命中すると、1ターンの間、対象の被ダメージを20%アップさせる。

**ランク3**：単体攻撃。450%のメンタルダメージを与える。命中すると、1ターンの間、対象の被ダメージを20%アップさせる。

### 錬金容器

**ランク1**：範囲回復。味方全員のHPを発動者の攻撃力×80%分回復する。さらに追加で【強固】を1スタック付与する。

**ランク2**：範囲回復。味方全員のHPを発動者の攻撃力×120%分回復する。さらに追加で【強固】を1スタック付与する。

**ランク3**：範囲回復。味方全員のHPを発動者の攻撃力×200%分回復する。さらに追加で【強固】を1スタック付与する。

## アルティメット：２６の副反応

単体攻撃。450%のメンタルダメージを与え、自身のMPが1増える。命中時、対象に1ターンの【気絶】状態を付与する。

## 伝承

**洞察 1・森の鈴**：アルティメットの発動後、味方全員がメディスンポケットの攻撃力×80%のHPを回復する。

**洞察 2・森の鈴Ⅱ**：バトル開始時、与ダメージが8%アップする。

**洞察 3・森の鈴Ⅲ**：自身のHPが50%以下の場合、回復率が10%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 18,000、獣の書の切れ端 ×6、砕けた骨 ×6、粗末なシルバーインゴット ×5 |
| 2 | 50 | 咬噛銭貨 40,000、獣の書の書冊 ×10、フォーチュンスペル ×6、ゴールデンペンデュラム ×3 |
| 3 | 60 | 咬噛銭貨 200,000、獣の書の全集 ×16、ブギーマン ×5、黄金の羊毛 ×3 |

## 塑造

**塑造 1**：**森の鈴**のHP回復量がメディスンポケットの攻撃力×120%分にアップする。

**塑造 2**：**錬金容器**スペルランク1/2/3の時、味方全員のHP回復量がそれぞれ発動者の攻撃力×90/135/220%分にアップする。

**塑造 3**：**固有慣習**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ170/280/500%にアップする。

**塑造 4**：**２６の副反応**の与えるメンタルダメージが500%にアップする。

**塑造 5**：**固有慣習**による被ダメージ増加効果が30%になる。

## 狂想

**瞬想 1・レベル 1**：**錬金容器**の対象のHPが50%以下の場合、使用者の攻撃力×回復係数のHPを回復する。対象のHPが50%を上回る場合、2ターンの間、使用者の攻撃力×回復係数×120%分のシールドを獲得する。

**瞬想 1・レベル 2**：**固有慣習**の発動時、自身が残りHPの10%を失い、2ターンの間、対象のクリティカル耐性率を30%ダウンさせ、クリティカル防御力を40%ダウンさせる。

**瞬想 1・レベル 3**：味方キャラが攻撃を受けると、自身が即座にランク1**錬金容器**を1回発動する（1ターンにつき最大2回まで発動）。

**錬金容器**の発動時、味方全員が残りHPの10%を失う。対象のHPが50%以下の場合、追加で使用者の失ったHPの25%分を回復する。

**瞬想 1・レベル 4**：**２６の副反応**の発動時、自身が残りHPの20%を消費し、追加で自身の失ったHP×150%分のジェネシスダメージを与える。

## 状態

- **強固**：攻撃を受けた時、ダメージ軽減+25%。（発動すると1スタック減少）
- **気絶**：行動不能

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Medicine Pocket | 兔毛手袋 | 兔毛手袋 | メディスンポケット | 메디슨 포켓 |
