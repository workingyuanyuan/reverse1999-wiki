---
title: "操作方法"
description: "リバース：1999 の操作：カードはクリックで使い、ドラッグで移動・融合する。PCでは1〜9キーで手札を使う。"
appliesTo: "リバース：1999、グローバル版クライアント 112.0.1112 と中国本土版クライアント 113.0.1455。キーはPC版クライアントのもの"
caveat: "最後の行動回数を使うとターンは自動で始まり、その後は取り消せない。ターンを終えるキーはない。キーはPC版クライアントの初期設定で、大半はプレイヤーが変更できる。"
lastVerified: 2026-12-23
aliases:
  - "Controls"
  - "조작법"
  - "Keybinds"
  - "Hotkeys"
  - "按鍵"
  - "快速鍵"
  - "按键"
  - "快捷键"
  - "キー設定"
  - "단축키"
  - "End turn"
sources:
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：key_binding.json（初期設定のキー）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_binding.json
  - title: "re1999-data、中国本土版クライアント 113.0.1455：key_binding.json（初期設定のキー）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data/blob/4ebd80c77aa9a039c66af13dfede16aba3404620/data/json/key_binding.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：key_block.json（割り当てられないキー）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/key_block.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：fight_technique.json（バトルテクニックのチュートリアル）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/fight_technique.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：guide_step.json（チュートリアルの手順）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/guide_step.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：loading_text.json（作戦マニュアルのヒント）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/loading_text.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：open.json（各機能が開放されるステージ）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/open.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：language_prefab.json（画面上の表記）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/json/language_prefab.json
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightViewHandCard.lua（手札、キー、ターンの開始）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCard.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightViewHandCardItem.lua（カードのクリック、ドラッグ、長押し）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewHandCardItem.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightViewPlayCardItem.lua（行動の取り消し）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewPlayCardItem.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightSkillSelectView.lua（敵のロック）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightSkillSelectView.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightViewClothSkill.lua（調律）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightViewClothSkill.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightQuitTipView.lua（ポーズメニュー）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightQuitTipView.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightAutoBtnView.lua（オートバトル）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/view/FightAutoBtnView.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightModel.lua（倍速の段階）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/FightModel.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightOperationDataMgr.lua（行動の終了条件、敵のロック）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationDataMgr.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightOperationItemData.lua（カードの対象）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/data/FightOperationItemData.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightCardDataHelper.lua（行動回数の消費と融合の条件）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/datahelper/FightCardDataHelper.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：FightEntityMO.lua（行動ごとのモキシー）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/fight/model/mo/FightEntityMO.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：StoryDialogAdapter.lua（ストーリーのキー）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/pcInput/activityAdapter/StoryDialogAdapter.lua
  - title: "re1999-data-global、グローバル版クライアント 112.0.1112：KeyMapAlertView.lua（キーの変更）"
    url: https://github.com/St-Pavlov-Foundation/re1999-data-global/blob/f62368e408c79bc76cfcb35af3209aa4caed9380/data/lua/modules/logic/settings/view/KeyMapAlertView.lua
  - title: "【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议（Bilibili、春风满马、2023-11-30）"
    url: https://www.bilibili.com/video/BV1pb4y1M7Mp/
---
## バトルのキー

| 操作 | マウスまたはタッチ | キーボード（PC） |
| --- | --- | --- |
| スペルまたはアルティメットを使う | カードをクリック | 1〜9：手札の左端から数えたカードの位置 |
| カードを選択して詳細を見る | カードを長押し。グローバル版は右クリックも可 | A：1枚左へ。D：1枚右へ |
| 選択中のカードを使う | カードをクリック | スペース |
| カードを移動する、2枚を融合する | カードを移動先へドラッグ | なし |
| そのターンの行動をすべて取り消す | 行動エリアをクリック | R |
| 敵をターゲットとしてロックする | 敵をクリック | Q：左隣の敵。E：右隣の敵 |
| 敵の詳細を見る | 敵を長押し。グローバル版は右クリックも可 | Tab（バトル情報） |
| 調律を開く、閉じる | アイコンをクリック | 左Ctrl |
| 調律を開いた状態でスキル1、2を使う | スキルをクリック | W、S |
| オートバトルのON、OFF | ボタンをクリック | F2 |
| 倍速 | ボタンをクリック | F1 |
| ポーズメニューを開く（バトルを続ける、リスタート、バトルから退出、チュートリアル） | ボタンをクリック | G（説明画面）またはEsc |
| 確認ウィンドウで決定、キャンセル | ボタンをクリック | Enter、Esc |

- 数字はカードではなく位置を表す。カードが手札から離れると、残りは左から数え直しになる。
- カードを選択していないとき、Aは手札の左端から、Dは右端から選び始める。
- ターンの進行中、オートバトル中、行動再現中は、カードのキーは効かない。ほかのウィンドウが開いているときやチュートリアルの手順中は、バトルのキーはどれも効かない。
- 味方1人に使うスペルでは味方のウィンドウが開く。効果を受けるキャラクターをクリックする。
- 調律はタイムキーパーのモキシーを消費する。チームがスペルを使う、移動する、融合するたびに、また毎ターンたまる。使えるのはそのターンにまだ行動していないときだけで、行動した後は先に取り消す（R）。
- ポーズメニューを開いた状態でEnterを押すと、確認なしですぐにバトルから退出する。Escはメニューを閉じてバトルに戻る。

## 1ターンの手順

1. 行動エリアの空きスロットを数える。1つがそのターンの行動1回にあたる。
2. 敵を1体ロックする。その敵に本源の相性が有利なカードには「有利」のマークが付く。カードは使った瞬間にロックしている敵に向かうので、同じターンのカードで別々の敵を狙える。ロックは、その敵が倒れるか別の敵をクリックするまで続く。
3. 空きスロットが埋まるまで、スペルを使い、移動し、融合する。行動回数が1回以上残っていれば、行動エリアのクリックで、直前の1つだけでなくそのターンの行動がすべて取り消される。
4. 最後の行動回数を使うか、手札に使えるカードがなくなると、ターンは自動で始まる。スペルを使わずに済ませたいときはカードを移動する。移動すると行動回数が減り、モキシーがたまる。

## 行動ごとの行動回数とモキシー

| 行動 | 消費する行動回数 | カードの持ち主のモキシー |
| --- | --- | --- |
| スペルを使う | 1 | +1 |
| アルティメットを使う | 1 | 消費する |
| カードを移動する | 1 | +1 |
| 2枚が融合する | 0 | +1 |

一部のキャラクターの能力はこの値を変える。また8人はモキシーの代わりに別のリソースをためる（[バトルの基本](/ja/systems/combat/)）。

## カードの融合

- 同じキャラクターの同じスペルで、ランクも同じ2枚が隣り合うと、1つ上のランクの1枚に融合する。最高はランク3。
- 隣り合わせる方法は2つある。1枚をもう1枚の隣へドラッグするか、間にあるカードを使う。間が詰まると2枚は融合し、行動回数はそれ以上かからない。
- アルティメットは融合しない。

## アルティメットを使えるとき

- キャラクターのモキシーが最大になると、次のターンの開始時にアルティメットのカードが手札に加わる。使い方はほかのカードと同じ。
- 使う前にモキシーを減らされると、そのカードは手札から消える。

## オートバトル、行動再現、倍速

| 機能 | 使い方 | 内容 | 開放ステージ |
| --- | --- | --- | --- |
| オートバトル | バトル中にF2またはボタン。もう一度押すとOFF | そのターンに残った行動回数を使い、続くターンも進める。手動でスペルは使えない。敵をクリックするとターゲットになり、もう一度クリックすると外れる。使えないステージもある | 1ST-11 |
| 行動再現 | クリア済みステージのチーム編成画面のボタン | 前回クリアしたときの編成で同じ指示を繰り返し、どちらも変更できない。全ての目標を達成してクリアすると記録が保存されるが、ストーリーステージの初回クリアは除く。倍率を上げると、ドロップと消費する活性が同じ倍率で増える。使えないステージもある | 1ST-11 |
| 倍速 | バトル中にF1またはボタン | X1とX2を切り替える。一部のモードにはX3もある | 1ST-01 |

## バトル以外のキー

| 画面 | キー |
| --- | --- |
| ホーム画面 | F1：ほえほえジュークボックス；F2：イベントセンター；バッククォート：プロフィール画面；E：メール；Q：ミッション；B：倉庫；R：銀行；Tab：設定；左Ctrl：UIの非表示；I：イベント入り口；H：イベント画面；Enter：ストーリー；W：ウィルダネス；C：キャラクター；S：召喚 |
| 第三の門 | W、A、S、D：移動；M：マップを開く/閉じる；B：アイテム欄を開く/閉じる；1〜9：1つ目〜9つ目のアイテム；G：説明画面；Tab：往日の記録 |
| ウィルダネス | G：説明画面；F1：咬噛銭貨を受け取る；F2：ダストを受け取る；F3：キャラクターとの絆を増やす；左Ctrl：UIの非表示；スペース：古の間に戻る；R：購入；Tab：配置プラン；C：キャラ招待；Enter：ウィルダネス編集；W、A、S、D：カメラの移動；Q：カメラを時計回りに回転；E：カメラを反時計回りに回転 |
| ストーリー | F1：オート再生；F2：スキップ；1〜3：返答を選ぶ |

## キーの変更

- PC版クライアントのホーム画面でTabを押し、最初のタブ「キー設定」を開く。タブの中のキーはホーム画面、第三の門、バトル画面、ウィルダネスの画面ごとに分かれている。
- キーをクリックし、新しいキーを押して決定する。同じ画面の別の操作がそのキーを使っている場合は、2つの操作のキーが入れ替わる。
- 全画面のEscと、バトルおよび第三の門の1〜9は、変更することも別の操作に割り当てることもできない。ストーリーと確認ウィンドウのキーも固定で、このタブには表示されない。
- 同じタブの「操作キー表示」をONにすると、画面に各キーが表示される。初期設定はOFF。

## プレイヤーが使うカード用語

| 書き方 | 意味 | 操作 |
| --- | --- | --- |
| 小技能、小牌（小技） | アルティメットに対する通常のスペル | カードをクリックする |
| 大招、开大（大技） | アルティメット | 手札に入ったらカードをクリックする |
| 1阶、2阶、3阶（ランク） | カードのランク | ランク1を2枚融合するとランク2、ランク2を2枚融合するとランク3 |
| 合牌、合成、升阶（融合） | 2枚を1つ上のランクの1枚にする | 同じカードの隣へドラッグするか、間のカードを使う |
| 攒牌、扣（温存） | カードを後のターンまで残す | ほかのカードに行動回数を使う |
| 过牌（手札を回す） | 新しいカードの場所を空ける | 手札を使うか融合する |
| 牌权（出せる枚数） | チームが1ターンに使える行動回数 | 空きスロットを数える |
| 21112、21212 | 1人のキャラクターの2種類のスペルを使う順番。[カエンボク](/ja/arcanists/spathodea/)では1がリトルボクサー、2が発火点で、最後の数字の後にアルティメットが続く[^1] | 最初の数字から最後の数字まで順に使う。何ターンかかってもよい |

[^1]: [【重返未来1999】放弃燃烧？可燃点0塑造全面评测丨机制详解 技能解析 循环建议（Bilibili、春风满马、2023-11-30）](https://www.bilibili.com/video/BV1pb4y1M7Mp/)
