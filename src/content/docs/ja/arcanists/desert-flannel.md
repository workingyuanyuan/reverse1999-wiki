---
title: "サンド・フランネル"
description: "サンド・フランネルは★5の獣本源の神秘学家で、反撃でリアルダメージを与え、チームを強化する。"
appliesTo: "リバース：1999、グローバル版クライアント 111.0.1077（バージョン 3.9）と中国本土版クライアント 113.0.1422（バージョン 4.1）"
caveat: "サンド・フランネルの洞察3がモキシーを与えるのは自身だけで、味方側の場にいる獣本源の神秘学家1体ごとに1、バトル開始時の一度だけである。"
lastVerified: 2026-11-22
aliases:
  - "Desert Flannel"
  - "沙絲絨"
  - "沙丝绒"
  - "데저트 플란넬"
art:
  - title: "Reverse: 1999 Wiki (Fandom)、File:Desert Flannel.png"
    url: https://reverse1999.fandom.com/wiki/File:Desert_Flannel.png
  - title: "画像ファイル、2023-12-24 アップロード"
    url: https://static.wikia.nocookie.net/reverse1999/images/e/e4/Desert_Flannel.png/revision/latest?cb=20231224045948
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
  - title: "Reverse: 1999 Wiki (Fandom)、Desert Flannel、版 84978"
    url: https://reverse1999.fandom.com/wiki/Desert_Flannel?oldid=84978
---

![サンド・フランネルの全身立ち絵](/art/characters/desert-flannel.webp)

| 項目 | 内容 |
| --- | --- |
| レア度 | ★5 |
| 本源 | 獣 |
| ダメージタイプ | リアル |
| タグ | サポート、アタッカー |
| 誕生日 | 9月22日 |
| 共鳴の変調 | [Z字型グループ](/ja/systems/resonance/)：通暁、誠実、慈悲、泰然自若、均衡調和 |
| ゲーム内のおすすめ心相 | [家族の導き手](/ja/psychubes/family-mentor/)、[二度目の人生](/ja/psychubes/her-second-life/) |
| 中国本土版の実装 | 2023-12-21 |
| グローバル版の実装 | 2024-05-09 |
| コスチューム | [天然の美](/ja/garments/pass/) |
| プロフィール | [表紙、単品、文化、コスチューム、ボイス](/ja/arcanists/desert-flannel/profile/) |

## ステータス

| 洞察 | レベル | HP | 攻撃力 | リアル防御力 | メンタル防御力 | クリティカルテクニック |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 1,381 | 230 | 122 | 120 | 231 |
| 0 | 30 | 2,097 | 349 | 185 | 182 | 231 |
| 1 | 40 | 3,515 | 584 | 310 | 304 | 261 |
| 2 | 50 | 5,242 | 871 | 462 | 454 | 291 |
| 3 | 60 | 6,167 | 1,024 | 543 | 534 | 321 |

洞察のたびにレベル1の値の13.4%（切り捨て）が加わり、表の値はそれを含む。心相と共鳴はこの基礎値に上乗せされる。

## スペル

### 混合ダブルス！

**ランク1**：単体攻撃。180%のリアルダメージを与える。自身が【状態強化】【カウンター】の場合、この攻撃時のクリティカル率とクリティカルダメージが25%アップする。

**ランク2**：単体攻撃。270%のリアルダメージを与える。自身が【状態強化】【カウンター】の場合、この攻撃時のクリティカル率とクリティカルダメージが25%アップする。

**ランク3**：単体攻撃。450%のリアルダメージを与える。自身が【状態強化】【カウンター】の場合、この攻撃時のクリティカル率とクリティカルダメージが25%アップする。

### 唯一の家族！

**ランク1**：自己カウンター。自身が【ポラビ】を1スタック、【瞬発力】を1スタック獲得する。

**ランク2**：自己カウンター。自身が【ポラビ】を2スタック、【瞬発力】を1スタック獲得する。

**ランク3**：自己カウンター。自身が【ポラビ】を3スタック、【瞬発力】を2スタック獲得する。

## アルティメット：ビビーポッポ、ポラビ！

範囲回復。味方全員のHPを発動者の攻撃力×100%分回復し、味方全員に【瞬発力】を2スタック付与する。追加で獣本源の味方キャラに【気勢】を2スタック付与する。

## 伝承

**洞察 1・牧人者**：【状態強化】【カウンター】の場合、クリティカル率が15%アップする。

**洞察 2・牧人者Ⅱ**：バトル開始時、クリティカルダメージが15%アップする。

**洞察 3・牧人者Ⅲ**：バトル開始時、フィールド上に【獣】本源の味方キャラが1体存在するごとに、自身のMP+1。（最大1回まで発動）

| 洞察 | 最大レベル | 素材 |
| --- | --- | --- |
| 1 | 40 | 咬噛銭貨 12,000、獣の書の切れ端 ×6、マグネシウムの結晶 ×4、リキッドテラー ×4 |
| 2 | 50 | 咬噛銭貨 30,000、獣の書の書冊 ×8、謎の骨 ×5、翼のカギ ×4 |
| 3 | 60 | 咬噛銭貨 120,000、獣の書の全集 ×12、ブギーマン ×4、ケーリュケイオン ×2 |

## 塑造

**塑造 1**：**ビビーポッポ、ポラビ**！の味方全員のHP回復量が発動者の攻撃力×120%分にアップする。

**塑造 2**：**ビビーポッポ、ポラビ**！の味方全員のHP回復量が発動者の攻撃力×140%分にアップする。

**塑造 3**：**混合ダブルス**！スペルランク1/2/3の時、自身が【状態強化】【カウンター】の場合、この攻撃時のクリティカル率とクリティカルダメージの上昇効果が35%になる。

**塑造 4**：**唯一の家族！**【ポラビ】の反撃時、クリティカル率とクリティカルダメージの上昇効果が35%になる。

**塑造 5**：**ビビーポッポ、ポラビ**！の味方全員のHP回復量が発動者の攻撃力×160%分にアップし、付与する【瞬発力】が3スタックにアップする。

## 状態

- **カウンター**：持続的なカウンター状態。攻撃を受けると効果が発動する。
- **ポラビ**：攻撃を受けると反撃し、150%のリアルダメージを与える。またこの反撃時のクリティカル率とクリティカルダメージが25%アップする。反撃は1回の追加行動と見なされる。（発動すると1スタック減少）
- **瞬発力**：攻撃時、ダメージボーナス+25%。（発動すると1スタック減少）
- **気勢**：攻撃時、スペル威力+20%。（発動すると1スタック減少）

## 名前

| 英語 | 簡体字中国語 | 繁体字中国語 | 日本語 | 韓国語 |
| --- | --- | --- | --- | --- |
| Desert Flannel | 沙丝绒 | 沙絲絨 | サンド・フランネル | 데저트 플란넬 |
