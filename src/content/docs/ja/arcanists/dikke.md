---
title: "パミエ"
description: "パミエは★5の獣本源の神秘学家で、ジェネシスダメージを上乗せしたメンタルダメージを与え、チーム全体を回復する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "強権がジェネシスダメージを上乗せするのはランク2からで、ランク1ではただのメンタルダメージ 200% の攻撃である。"
lastVerified: 2026-11-22
aliases:
  - "Dikke"
  - "帕米埃"
  - "디케"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Dikke.png"
    url: https://reverse1999.fandom.com/wiki/File:Dikke.png
  - title: "画像ファイル、2023-11-03 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/b/b9/Dikke.png/revision/latest?cb=20231103040402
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
  - title: "Reverse: 1999 Wiki (Fandom)、Dikke、版 84980"
    url: https://reverse1999.fandom.com/wiki/Dikke?oldid=84980
---

![パミエの全身立ち絵](/art/characters/dikke.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 獣 |
| ダメージタイプ | メンタル |
| タグ | 回復 |
| 誕生日 | 10月10日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [苦しい旅の途中](/ja/psychubes/take-the-hard-journey/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| コスチューム | [上向きのやり](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/dikke/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 235 | 106 | 124 | 216 |
| 0 | 30 | 2,097 | 356 | 161 | 188 | 216 |
| 1 | 40 | 3,515 | 596 | 269 | 315 | 244 |
| 2 | 50 | 5,242 | 889 | 401 | 470 | 272 |
| 3 | 60 | 6,167 | 1,046 | 472 | 553 | 300 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 強権

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。200%のメンタルダメージを与え、追加で自身の攻撃力×50%のジェネシスダメージを与える。

**ランク3**：単体攻撃。300%のメンタルダメージを与え、追加で自身の攻撃力×100%のジェネシスダメージを与える。

### ジャスティス

**ランク1**：範囲回復。味方全員のHPを発動者の攻撃力×60%分回復する。対象のHPが50%以下の場合、さらに追加で発動者の攻撃力×30%分を回復する。

**ランク2**：範囲回復。味方全員のHPを発動者の攻撃力×90%分回復する。対象のHPが50%以下の場合、さらに追加で発動者の攻撃力×45%分を回復する。

**ランク3**：範囲回復。味方全員のHPを発動者の攻撃力×150%分回復する。対象のHPが50%以下の場合、さらに追加で発動者の攻撃力×75%分を回復する。

## アルティメット：マベリック・ジャッジメント

単体攻撃。自身の全ての【ステータス低下】【状態異常】【行動阻害】を解除し、1ターンの【弱体無効】状態になる。対象に400%のメンタルダメージを与え、追加で攻撃力×100%のジェネシスダメージを与える。

## 伝承

**洞察 1・フェアネス**：攻撃時、自身の残りHP割合が対象より高い場合、攻撃力が15%アップする。

**洞察 2・フェアネスⅡ**：バトル開始時、攻撃力が5%アップする。

**洞察 3・フェアネスⅢ**：攻撃時、自身の残りHP割合が対象より低い場合、HP吸収率が15%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、獣の書の切れ端 ×6、マグネシウムの結晶 ×4、粗末なシルバーインゴット ×4 |
| 2 | 50 | 咬噛銭貨 30,000、獣の書の書冊 ×8、謎の骨 ×4、予言の鳥 ×3 |
| 3 | 60 | 咬噛銭貨 120,000、獣の書の全集 ×12、プラチナウィジャボード ×4、黄金の羊毛 ×2 |

## 塑造

**塑造 1**：**マベリック・ジャッジメント**の与えるジェネシスダメージが発動者の攻撃力×130%にアップする。

**塑造 2**：**強権**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/230/350%にアップする。

**塑造 3**：**マベリック・ジャッジメント**の与えるジェネシスダメージが発動者の攻撃力×170%にアップする。

**塑造 4**：**ジャスティス**スペルランク1/2/3の時、HP回復量がそれぞれ発動者の攻撃力×70/105/175%分にアップする。

**塑造 5**：**マベリック・ジャッジメント**の与えるジェネシスダメージが発動者の攻撃力×210%にアップする。

## 状態

- **行動阻害**：気絶、石化、悪夢、氷結、武装解除、沈黙、封印など、キャラクターの行動を阻害する効果。
- **弱体無効**：【ステータス低下】【状態異常】【行動阻害】にかからなくなる。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Dikke | 帕米埃 | 帕米埃 | パミエ | 디케 |
