---
title: "カシャパシャ"
description: "カシャパシャは★5の霊本源の神秘学家で、メンタルダメージを与え、敵を失明させてモキシーを減らす。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "アルティメットと洞察1の伝承で得る隠見が 50% 軽減するのはリアルダメージだけであり、メンタルダメージは軽減しない。"
lastVerified: 2026-11-22
aliases:
  - "Click"
  - "喀嚓喀嚓"
  - "클릭"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Click.png"
    url: https://reverse1999.fandom.com/wiki/File:Click.png
  - title: "画像ファイル、2023-10-25 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/f/f7/Click.png/revision/latest?cb=20231025055543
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
  - title: "Reverse: 1999 Wiki (Fandom)、Click、版 89873"
    url: https://reverse1999.fandom.com/wiki/Click?oldid=89873
---

![カシャパシャの全身立ち絵](/art/characters/click.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 霊 |
| ダメージタイプ | メンタル |
| タグ | アタッカー |
| 誕生日 | 6月28日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [長い夜話](/ja/psychubes/long-night-talk/)、[苦しい旅の途中](/ja/psychubes/take-the-hard-journey/)、[いざ出航](/ja/psychubes/lets-set-sail/) |
| 中国本土版の実装 | 2023-05-31 |
| グローバル版の実装 | 2023-10-26 |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/click/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,520 | 248 | 126 | 101 | 203 |
| 0 | 30 | 2,307 | 377 | 192 | 154 | 203 |
| 1 | 40 | 3,866 | 632 | 321 | 257 | 230 |
| 2 | 50 | 5,765 | 942 | 478 | 383 | 257 |
| 3 | 60 | 6,783 | 1,108 | 562 | 450 | 284 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 傍観者

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象に1ターンの【盲目】状態を付与する。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。命中時、対象に2ターンの【盲目】状態を付与する。

### 目撃者

**ランク1**：単体攻撃。200%のメンタルダメージを与える。

**ランク2**：単体攻撃。250%のメンタルダメージを与える。命中時、対象のMP-1。

**ランク3**：単体攻撃。400%のメンタルダメージを与える。命中時、対象のMP-2。

## アルティメット：高価な写真

範囲攻撃。敵全員に300%のメンタルダメージを与える。また味方に1ターンの【隠見】状態を付与する。

## 伝承

**洞察 1・新撮影論**：2ターンごとに、1ターンの【隠見】状態になる。

**洞察 2・新撮影論Ⅱ**：バトル開始時、被ダメージが8%ダウンする。

**洞察 3・新撮影論Ⅲ**：自身が【隠見】状態の時、貫通率が30%アップする。

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、木の書の切れ端 ×3、獣の書の切れ端 ×3、砕けた骨 ×4、粗末なシルバーインゴット ×4 |
| 2 | 50 | 咬噛銭貨 30,000、木の書の書冊 ×4、獣の書の書冊 ×4、フォーチュンスペル ×6、ゴールデンペンデュラム ×2 |
| 3 | 60 | 咬噛銭貨 120,000、木の書の全集 ×6、獣の書の全集 ×6、ブギーマン ×4、黄金の羊毛 ×2 |

## 塑造

**塑造 1**：**高価な写真**の与えるメンタルダメージが350%にアップする。

**塑造 2**：**傍観者**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/280/450%にアップする。

**塑造 3**：**高価な写真**の与えるメンタルダメージが400%にアップする。

**塑造 4**：**目撃者**スペルランク1/2/3の時、与えるメンタルダメージがそれぞれ220/280/450%にアップする。

**塑造 5**：**高価な写真**の与えるメンタルダメージが450%にアップする。

## 状態

- **盲目**：単体攻撃時、ダメージボーナス-30%。
- **隠見**：リアルタイプの攻撃を受けた時、ダメージ軽減+50%。

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Click | 喀嚓喀嚓 | 喀嚓喀嚓 | カシャパシャ | 클릭 |
