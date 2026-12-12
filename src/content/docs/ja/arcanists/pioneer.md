---
title: "パイオニア"
description: "パイオニアは★3の霊本源の神秘学家で、メンタルダメージを与え、味方にシールドを張り、位置に応じたバフを得る。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "パイオニアの移動販売員バフは自身の位置（1〜4）によって決まり、毎ターン開始時と位置移動のたびに判定し直される。"
lastVerified: 2026-11-22
aliases:
  - "Pioneer"
  - "先驅者"
  - "先驱者"
  - "파이오니어"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Pioneer.png"
    url: https://reverse1999.fandom.com/wiki/File:Pioneer.png
  - title: "画像ファイル、2024-07-01 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/2/2b/Pioneer.png/revision/latest?cb=20240701152347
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
  - title: "Reverse: 1999 Wiki (Fandom)、Pioneer、版 102344"
    url: https://reverse1999.fandom.com/wiki/Pioneer?oldid=102344
---

![パイオニアの全身立ち絵](/art/characters/pioneer.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★3 |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| タグ | シールド、位置移動、サポート |
| 誕生日 | 7月9日 |
| 共鳴の変調 | [U字型グループ](/ja/systems/resonance/)：亢奮、満足、沈静、節制、泰然自若 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2024-06-27 |
| グローバル版の実装 | 2024-10-31 |
| コスチューム | [偶像の美飾](/ja/garments/events/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/pioneer/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,596 | 209 | 116 | 116 | 200 |
| 0 | 30 | 2,422 | 318 | 176 | 176 | 200 |
| 1 | 40 | 4,059 | 533 | 294 | 294 | 226 |
| 2 | 50 | 6,053 | 794 | 438 | 438 | 252 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 差別化競争

**ランク1**：単体攻撃。200%のメンタルダメージを与える。その後、自身が1つ前の位置に移動する。

**ランク2**：単体攻撃。300%のメンタルダメージを与える。その後、自身が2つ前の位置に移動する。

**ランク3**：単体攻撃。500%のメンタルダメージを与える。その後、自身が3つ前の位置に移動する。

### 取引成立の会釈

**ランク1**：自己カウンター。2ターンの間、自身が【挑発】状態になり、リアル防御力とメンタル防御力が25%アップする。その後、自身が1つ後ろの位置に移動する。

**ランク2**：自己カウンター。2ターンの間、自身が【挑発】状態になり、リアル防御力とメンタル防御力が30%アップする。その後、自身が2つ後ろの位置に移動する。

**ランク3**：自己カウンター。3ターンの間、自身が【挑発】状態になり、リアル防御力とメンタル防御力が35%アップする。その後、自身が3つ後ろの位置に移動する。

## アルティメット：窓か、あるいは架け橋か

単体バフ。2ターンの間、対象にパイオニアの最大HP×50%分のシールドを付与し、パイオニアが対象と位置を交換する。位置交換後、対象がその位置に対応する【移動販売員】バフを獲得し、当該バフの持続ターン数+1。

## 伝承

**洞察 1・移動販売員**：ターン開始時及び位置移動後、自身の位置によってバフを獲得する。

チーム1番目：【情熱的なおすすめ】。チーム2番目：【セール企画】。チーム3番目：【リスク管理】。チーム4番目：【アフターサービス】。

**洞察 2・移動販売員Ⅱ**：バトル開始時、被ダメージが8%ダウンする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 5,000、木の書の切れ端 ×1、獣の書の切れ端 ×1、マグネシウムの結晶 ×2 |
| 2 | 50 | 咬噛銭貨 20,000、木の書の書冊 ×2、獣の書の書冊 ×2、謎の骨 ×2、予言の鳥 ×2 |

## 塑造

**塑造 1**：**差別化競争**の与えるメンタルダメージが230/350/570%にアップする。

**塑造 2**：**取引成立の会釈**スペルランク1/2/3の時、リアル防御力とメンタル防御力の上昇効果がそれぞれ30/35/40%になる。

**塑造 3**：**窓か、あるいは架け橋か**によって獲得するシールドが最大HP×70%分にアップする。

**塑造 4**：**移動販売員**【セール企画】によるダメージボーナスとダメージ軽減の上昇効果が25%になる。

**塑造 5**：**移動販売員**【情熱的なおすすめ】によるクリティカル率とクリティカルダメージの上昇効果が30%になる。

## 状態

- **挑発**：敵の注意を引きつける。一部の攻撃を受けた際に、優先的に攻撃の対象に選ばれる。
- **情熱的なおすすめ**：クリティカル率+20%、クリティカルダメージ+20%。
- **セール企画**：ダメージボーナス+20%、ダメージ軽減+20%。
- **リスク管理**：ダメージ軽減+20%、再生率+20%。
- **アフターサービス**：攻撃を受けると、このダメージの30%を反射する（自身の最大HPの200%まで）。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Pioneer | 先驱者 | 先驅者 | パイオニア | 파이오니어 |
