---
title: "X"
description: "Xは★5の知本源の神秘学家で、リアルダメージを与え、敵のバフとカウンターを解除し、モキシーを奪う。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "Xのスペルはどちらもランク1では何も解除しない。解除と、洞察1でそれに加わる沈黙は、ランク2から始まる。"
lastVerified: 2026-11-22
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:X.png"
    url: https://reverse1999.fandom.com/wiki/File:X.png
  - title: "画像ファイル、2023-11-03 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/a/a5/X.png/revision/latest?cb=20231103041231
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
  - title: "Reverse: 1999 Wiki (Fandom)、X、版 85078"
    url: https://reverse1999.fandom.com/wiki/X?oldid=85078
---

![Xの全身立ち絵](/art/characters/x.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 知 |
| ダメージタイプ | リアル |
| タグ | アタッカー、バフ解除、行動阻害 |
| 誕生日 | 5月30日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [美しい新世界](/ja/psychubes/brave-new-world/)、[ホップスコッチ](/ja/psychubes/hopscotch/)、[二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [沈黙の呼吸](/ja/garments/store/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/x/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,520 | 241 | 121 | 121 | 203 |
| 0 | 30 | 2,307 | 367 | 183 | 183 | 203 |
| 1 | 40 | 3,866 | 614 | 307 | 307 | 230 |
| 2 | 50 | 5,765 | 916 | 458 | 458 | 257 |
| 3 | 60 | 6,783 | 1,077 | 538 | 538 | 284 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### アノードとカソード

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。250%のリアルダメージを与え、さらに対象の全ての【ステータス上昇】【状態強化】を解除する。

**ランク3**：単体攻撃。450%のリアルダメージを与え、さらに対象の全ての【ステータス上昇】【状態強化】を解除する。

### コーヒーかティーか

**ランク1**：単体攻撃。200%のリアルダメージを与える。

**ランク2**：単体攻撃。250%のリアルダメージを与え、さらに対象の全ての【カウンター】状態を解除する。

**ランク3**：単体攻撃。450%のリアルダメージを与え、さらに対象の全ての【カウンター】状態を解除する。

## アルティメット：ミニマリズムとマキシマリズム

範囲攻撃。敵全員に250%のリアルダメージを与える。命中時、対象のMPを2減らす。

## 伝承

**洞察 1・副作用の効用**：敵の【ステータス上昇】【状態強化】を解除するごとに、その対象に1ターンの【沈黙】状態を付与する。【カウンター】状態を解除するごとに、その対象に2ターンの【沈黙】状態を付与する。

**洞察 2・副作用の効用Ⅱ**：バトル開始時、与ダメージが8%アップする。

**洞察 3・副作用の効用Ⅲ**：アルティメットの発動後、敵に1ターンの【動揺】状態を付与する。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、岩の書の切れ端 ×3、星の書の切れ端 ×3、マグネシウムの結晶 ×4、謎の骨 ×3 |
| 2 | 50 | 咬噛銭貨 30,000、岩の書の書冊 ×4、星の書の書冊 ×4、粗末なシルバーインゴット ×4、予言の鳥 ×3 |
| 3 | 60 | 咬噛銭貨 120,000、岩の書の全集 ×6、星の書の全集 ×6、プラチナウィジャボード ×4、ミスティルテイン ×2 |

## 塑造

**塑造 1**：**ミニマリズムとマキシマリズム**の与えるリアルダメージが300%にアップする。

**塑造 2**：**アノードとカソード**スペルランク1/2/3の時、与えるリアルダメージがそれぞれ220/280/500%にアップする。

**塑造 3**：**ミニマリズムとマキシマリズム**の与えるリアルダメージが350%にアップする。

**塑造 4**：**コーヒーかティーか**スペルランク1/2/3の時、与えるリアルダメージがそれぞれ220/280/500%にアップする。

**塑造 5**：**ミニマリズムとマキシマリズム**の与えるリアルダメージが400%にアップする。

## 状態

- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **沈黙**：バフ・デバフ・ヒール・カウンター系スペルが使用できない。
- **動揺**：MPが得られない。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| X | X | X | X | X |
