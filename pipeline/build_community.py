"""Write the community section (社群攻略, /community/) from records/community/: one guide page per
arcanist a guide is about, the tier list page, the teams page, and the index, in en, zh-tw, ja and ko.

  python3 -I pipeline/build_community.py
  python3 -I pipeline/build_community.py --check <claims.json> [<sources.json>]   # validate one claims file (with sources not yet recorded), write nothing

Run it before scripts/to-zh-cn.py, which writes the zh-cn pages from the zh-tw ones as for every
other page. The claims carry no zh-cn text.

records/community/sources.json holds one record per guide video: creator, platform, title,
address (`mirror` is the creator's own upload of the same video on YouTube, the copy that was read
where there is one, and the one a page links first), publication and reading dates, the game version
and server the creator played, the arcanist it is about. records/community/claims.json holds one
record per piece of advice, with the second of the video it rests on (`at`) or the id of the
creator's comment (`reply`); a page links each source once per section, the anchors stay in the
records. Kinds and fields: `_about` of claims.json.

A source's subject is an arcanist, or one of two topics. `tier-list`: a version tier list, with its
scale (the creator's tiers, best first), its conditions and the caveat the page carries while it
shows one list, each in en, zh-tw, ja and ko, and one `tier` claim per arcanist rated, with
`euphoria` true where the chart marks the arcanist's card 「狂」: the creator rated the arcanist with
their Euphoria (owner, 2026-12-16); an arcanist without a Euphoria in its record cannot be. The tier list
page shows, of the newest version that has a list, each creator's latest list (a list for the second
half of a version replaces the same creator's list for the first half), one column per list, rows in
the order of records/arcanists.json. `teams`: a team video about no single arcanist (several teams,
one team's play, a full stage run); its teams go on the teams page, one section per video. A team
video about one arcanist's team takes that arcanist as its subject. A guide about two arcanists is
two source records, one per subject, with the same address.

Every name inside a claim is the creator's Simplified Chinese name of a thing the site's records
hold and resolves here, or the build stops: arcanists against records/arcanists.json, Psychubes
against the titles of the Psychube pages in each language. In Korean, a particle right after a
placeholder (은/는, 이/가, 을/를, 과/와, 으로/로) is set to fit the name it becomes.

The site never merges or ranks: every claim is shown under its creator's name, tiers keep the
creator's scale, and pages follow the order of records/arcanists.json. Each arcanist shows only the guides of the newest game version that
covers it; older claims stay in the records (../COMMUNITY.md).
"""

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from scaffold import UNOFFICIAL, L as SITE_L  # noqa: E402  names no client has yet in a language; Afflatus names

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.join(ROOT, 'src', 'content', 'docs')
REC = os.path.join(ROOT, 'records', 'community')
LANGS = ('en', 'zh-tw', 'ja', 'ko')
TEXT_LANGS = set(LANGS)
REC_LANG = {'en': 'en', 'zh-tw': 'zh-TW', 'ja': 'ja', 'ko': 'ko'}
PREFIX = {'en': '', 'zh-tw': 'zh-tw/', 'ja': 'ja/', 'ko': 'ko/'}
KINDS = ('gain', 'team', 'build', 'reason', 'tip', 'tier')
TOPIC_PAGES = ('tier-list', 'teams')  # subjects of a source that are not an arcanist
TEAM_KINDS = ('team', 'build', 'reason', 'tip')  # the kinds a source of the teams page holds
GAIN_ROWS = 12
SOURCE_ROWS = 32
DESC_MAX = {'en': 110, 'zh-tw': 70, 'ja': 70, 'ko': 90}  # as maxDescription in src/lib/site.mjs, which the build checks
# The guide pages are listed on one index page per Afflatus, as the arcanists are
# (pipeline/write_indexes.py): one list of every guide passes the 5,000 characters a fetch returns.
AFFLATUS = ('Star', 'Mineral', 'Beast', 'Plant', 'Spirit', 'Intellect')
TWO = {101: ('Mineral', 'Star')}  # career code of The Twins -> both Afflatus
ZH_CN_AFF = {'Star': '星', 'Mineral': '岩', 'Beast': '兽', 'Plant': '木', 'Spirit': '灵', 'Intellect': '智'}
ZH_CN_AFF_TITLE = '{a}灵感角色攻略'
# role: what the arcanist does and how the creator rates it; skills: incantations, ultimate, Insight
# and level; portray: Portrait levels; psychube; resonance; euphoria; teams (and team:<key>); play:
# how to play the cards. The order is that of the h2 sections of a guide page.
TOPICS = ('role', 'skills', 'portray', 'psychube', 'resonance', 'euphoria', 'teams', 'play')
VIDEO = ('Bilibili', 'YouTube')
# The default keys that open every guide page with advice on card play, so that one page is enough to
# go from an order of cards to the actions. The facts are those of systems/controls.md, which holds
# their sources; change both together.
KEY_SOURCES = ('key_binding.json', 'fight_technique.json', 'FightViewHandCard.lua', 'FightOperationDataMgr.lua')
KEYS = {
    'en': dict(title='Default keys', head=['Action', 'Mouse or touch', 'Keyboard (PC)'],
               rows=[['Cast an incantation or the Ultimate', 'Click the card', '1 to 9, counted from the left end of the hand'],
                     ['Move a card, merge two cards', 'Drag the card', 'None'],
                     ['Lock an enemy as the target', 'Click the enemy', 'Q: to the left. E: to the right'],
                     ["Take back all of the round's actions", 'Click the action area', 'R']],
               notes=['Two cards of the same incantation and rank merge into one of the next rank once they stand next to each other.',
                      'Casting a card and moving one spend 1 AP each, and the round starts by itself when the last AP is spent ([Controls](/systems/controls/)).']),
    'zh-tw': dict(title='預設按鍵', head=['動作', '滑鼠或觸控', '鍵盤（PC）'],
                  rows=[['施放咒語或至終的儀式', '點擊該張牌', '1 至 9，由手牌最左邊數起'],
                        ['移動一張牌、融合兩張牌', '拖動該張牌', '無'],
                        ['鎖定敵人作為目標', '點擊該敵人', 'Q：往左。E：往右'],
                        ['撤銷本回合所有行動', '點擊行動區', 'R']],
                  notes=['同一種咒語、同一階次的兩張牌相鄰時，會融合成高一階的一張。',
                         '施放一張牌與移動一張牌各消耗 1 個行動點，最後一個行動點用掉後回合自動開始（[操作方法](/zh-tw/systems/controls/)）。']),
    'ja': dict(title='初期設定のキー', head=['操作', 'マウスまたはタッチ', 'キーボード（PC）'],
               rows=[['スペルまたはアルティメットを使う', 'カードをクリック', '1〜9。手札の左端から数える'],
                     ['カードを移動する、2枚を融合する', 'カードをドラッグ', 'なし'],
                     ['敵をターゲットとしてロックする', '敵をクリック', 'Q：左へ。E：右へ'],
                     ['そのターンの行動をすべて取り消す', '行動エリアをクリック', 'R']],
               notes=['同じスペルで同じランクの2枚が隣り合うと、1つ上のランクの1枚に融合する。',
                      'カードを使うのも移動するのも行動回数を1回消費し、最後の1回を使うとターンは自動で始まる（[操作方法](/ja/systems/controls/)）。']),
    'ko': dict(title='기본 조작키', head=['동작', '마우스 또는 터치', '키보드(PC)'],
               rows=[['주문 또는 최종 술식 시전', '카드를 클릭', '1~9, 패의 왼쪽 끝부터 센다'],
                     ['카드 이동, 두 장 융합', '카드를 드래그', '없음'],
                     ['적을 목표로 고정', '적을 클릭', 'Q: 왼쪽. E: 오른쪽'],
                     ['이번 턴의 모든 행동 취소', '행동 구역을 클릭', 'R']],
               notes=['같은 주문이고 단계도 같은 두 장이 나란히 놓이면 한 단계 높은 한 장으로 융합된다.',
                      '카드 시전과 이동은 각각 행동을 1회 쓰며, 마지막 행동을 쓰면 턴이 저절로 시작된다([조작법](/ko/systems/controls/)).']),
}

T = {
    'en': dict(
        section='Community guides', arcanists='Arcanists', sources='Sources',
        creator='Creator', video='Guide', published='Published', server='Server', version='Version', subject='Arcanist',
        cn='CN server', sep=', ', or_=' or ', paren='{a} ({b})',
        idx_desc='Reverse: 1999 player guides: advice on {n} arcanist{s} from {v} guide video{vs} on {platforms}.',
        applies='{versions}, {server}; {n} guide{s} by {creators} ({platforms}, published {dates}; read {read})',
        src_title='{title} ({platform}, {creator}, {date})',
        idx_caveat='Every recommendation is a named creator\'s, for the game version and server the creator played, not game data.',
        aff_title='{a} arcanist guides', aff_desc='Player guides: advice on {n} {a} arcanist{s} from {v} guide video{vs} on {platforms}.',
        range='Versions {a} to {b}',
        creators_n='{n} creators', title='{name} guide', desc='The strength and play of {name} were evaluated by {creators} in version {v}.',
        caveat='Every figure and rating is the creator\'s own, under the conditions in its row, for the game version and server the creator played.',
        role='Role and rating', skills='Incantations and Insight', portray='Portrait', psychube='Psychubes', resonance='Resonance',
        euphoria='Euphoria', teams='Teams', play='Card play',
        item='Item', gain='Gain ({who})', cond='Conditions', portray_n='Portrait {n}',
        members='Members', reason='Reason', tip='Tip', arcanist='Arcanist', psy='Psychube ({who})', note='Note',
        tier_title='Tier list', tier_desc='Reverse: 1999 tier list for version {v}: {creators} rated {n} arcanists.',
        tier_caveat='A tier means something only within its own list: {scales}. Each creator states other conditions.',
        tier_scale='{who} uses {k} tiers ({a} to {b})', tiers='Tiers by arcanist', tier='Tier ({who})', tier_euph='{v} (with Euphoria)',
        conditions='Conditions of each list', scale='Tiers (best first)',
        teams_title='Teams', teams_desc='{platforms} guide creators\' teams: {n} team{s} from {v} guide video{vs}.',
        teams_caveat='Every team is the creator\'s own, for the game version and server the creator played.',
        teams_part='{who}, {date}'),
    'zh-tw': dict(
        section='社群攻略', arcanists='角色', sources='來源',
        creator='創作者', video='攻略', published='發布日期', server='伺服器', version='遊戲版本', subject='角色',
        cn='國服', sep='、', or_='或', paren='{a}（{b}）',
        idx_desc='《重返未來：1999》玩家攻略：{platforms} 上 {v} 部攻略影片對 {n} 名角色的建議。',
        applies='{versions}，{server}；{creators}的 {n} 份攻略（{platforms}，{dates} 發布，{read} 讀取）',
        src_title='{title}（{platform}，{creator}，{date}）',
        idx_caveat='每項建議都是具名創作者對其所玩版本與伺服器的推薦，不是遊戲資料。',
        aff_title='{a}靈感角色攻略', aff_desc='{platforms} 上 {v} 部攻略影片對 {n} 名{a}靈感角色的建議。', range='{a} 至 {b} 版',
        creators_n=' {n} 位創作者', title='{name}攻略', desc='{name}的強度與玩法，由{creators}在 {v} 版評測。',
        caveat='每項數字與評價都是創作者在該列條件下、於其所玩版本與伺服器的看法。',
        role='定位與評價', skills='咒語與洞悉', portray='塑造', psychube='心相', resonance='共鳴',
        euphoria='狂想', teams='配隊', play='出牌',
        item='項目', gain='收益（{who}）', cond='條件', portray_n='塑造 {n}',
        members='成員', reason='理由', tip='技巧', arcanist='角色', psy='心相（{who}）', note='備註',
        tier_title='強度榜', tier_desc='《重返未來：1999》{v} 版強度榜：{creators}為 {n} 名角色排的梯度。',
        tier_caveat='梯度只在各自的榜內有意義：{scales}。各榜的評估條件也不同。',
        tier_scale='{who}分 {k} 級（{a} 到 {b}）', tiers='各角色的梯度', tier='梯度（{who}）', tier_euph='{v}（含狂想）',
        conditions='各榜的條件', scale='梯度（由高到低）',
        teams_title='配隊', teams_desc='{platforms} 攻略創作者的配隊：{v} 部攻略影片中的 {n} 支隊伍。',
        teams_caveat='每支隊伍都是創作者在其所玩版本與伺服器上的配法。',
        teams_part='{who}，{date}'),
    'ja': dict(
        section='コミュニティ攻略', arcanists='キャラクター', sources='出典',
        creator='投稿者', video='攻略（中国語）', published='投稿日', server='サーバー', version='ゲームバージョン', subject='キャラクター',
        cn='中国サーバー', sep='、', or_='または', paren='{a}（{b}）',
        idx_desc='『リバース：1999』のプレイヤー攻略：{platforms}の攻略動画 {v} 本によるキャラクター {n} 人への助言。',
        applies='{versions}、{server}；{creators}の攻略 {n} 件（{platforms}、{dates} 投稿、{read} 確認）',
        src_title='{title}（{platform}、{creator}、{date}）',
        idx_caveat='どの推奨も、名前のある投稿者がプレイしたバージョンとサーバーでの推奨であり、ゲームデータではない。',
        aff_title='{a}本源キャラクター攻略', aff_desc='{platforms}の攻略動画 {v} 本による{a}本源のキャラクター {n} 人への助言。',
        range='バージョン {a}〜{b}',
        creators_n='投稿者 {n} 人', title='{name}攻略', desc='{name}の強さと使い方は、バージョン {v} で{creators}が評価した。',
        caveat='どの数値と評価も、投稿者がその行の条件で、プレイしたバージョンとサーバーについて示したものである。',
        role='役割と評価', skills='スペルと洞察', portray='塑造', psychube='心相', resonance='共鳴',
        euphoria='狂想', teams='編成', play='カードの使い方',
        item='項目', gain='効果（{who}）', cond='条件', portray_n='塑造{n}',
        members='メンバー', reason='理由', tip='コツ', arcanist='キャラクター', psy='心相（{who}）', note='注記',
        tier_title='ティア表', tier_desc='『リバース：1999』Ver.{v}のティア表：{creators}がキャラクター {n} 人に付けた段階。',
        tier_caveat='段階はそれぞれの表の中でのみ意味を持つ：{scales}。表ごとに評価の条件も異なる。',
        tier_scale='{who}は {k} 段階（{a}〜{b}）', tiers='キャラクターごとの段階', tier='段階（{who}）', tier_euph='{v}（狂想込み）',
        conditions='各表の条件', scale='段階（上から順に）',
        teams_title='編成', teams_desc='{platforms}の攻略投稿者による編成：攻略動画 {v} 本の {n} 編成。',
        teams_caveat='どの編成も、投稿者がプレイしたバージョンとサーバーでの組み方である。',
        teams_part='{who}、{date}'),
    'ko': dict(
        section='커뮤니티 공략', arcanists='캐릭터', sources='출처',
        creator='제작자', video='공략(중국어)', published='게시일', server='서버', version='게임 버전', subject='캐릭터',
        cn='중국 서버', sep=', ', or_=' 또는 ', paren='{a}({b})',
        idx_desc='리버스: 1999 플레이어 공략: {platforms} 공략 영상 {v}편이 캐릭터 {n}명에게 준 조언.',
        applies='{versions}, {server}; {creators}의 공략 {n}건({platforms}, {dates} 게시, {read} 확인)',
        src_title='{title} ({platform}, {creator}, {date})',
        idx_caveat='모든 추천은 이름이 밝혀진 제작자가 자신이 플레이한 버전과 서버에서 한 추천이며 게임 데이터가 아니다.',
        aff_title='{a} 영감 캐릭터 공략', aff_desc='{platforms} 공략 영상 {v}편이 {a} 영감 캐릭터 {n}명에게 준 조언.', range='{a}~{b} 버전',
        creators_n='제작자 {n}명', title='{name} 공략', desc='{name}의 성능과 운용은 {v} 버전에서 {creators}의 평가를 받았다.',
        caveat='모든 수치와 평가는 제작자가 해당 행의 조건에서, 자신이 플레이한 버전과 서버를 기준으로 낸 것이다.',
        role='역할과 평가', skills='주문과 통찰', portray='형상', psychube='의지', resonance='공명',
        euphoria='광상', teams='파티', play='카드 운용',
        item='항목', gain='효과({who})', cond='조건', portray_n='형상 {n}',
        members='멤버', reason='이유', tip='팁', arcanist='캐릭터', psy='의지({who})', note='비고',
        tier_title='티어표', tier_desc='리버스: 1999 {v} 버전 티어표: {creators}의 캐릭터 {n}명 등급.',
        tier_caveat='등급은 각 표 안에서만 의미가 있다: {scales}. 표마다 평가 조건도 다르다.',
        tier_scale='{who}의 {k}단계({a}~{b})', tiers='캐릭터별 등급', tier='등급({who})', tier_euph='{v}(광상 포함)',
        conditions='표별 조건', scale='등급(높은 순)',
        teams_title='파티', teams_desc='{platforms} 공략 제작자의 파티: 공략 영상 {v}편의 파티 {n}개.',
        teams_caveat='모든 파티는 제작자가 자신이 플레이한 버전과 서버에서 짠 구성이다.',
        teams_part='{who}, {date}'),
}
VERSION_WORD = {'en': 'Version {v}', 'zh-tw': '{v} 版', 'ja': 'バージョン {v}', 'ko': '{v} 버전'}
DATES = {'en': ('{a}', '{a} to {b}'), 'zh-tw': ('{a}', '{a} 至 {b}'), 'ja': ('{a}', '{a}〜{b}'), 'ko': ('{a}', '{a}~{b}')}
INDEX_ALIASES = ['社群攻略', 'Reverse: 1999 guides', '重返未來攻略', '重返未来攻略', '1999攻略']
TIER_ALIASES = ['强度榜', '节奏榜', 'Reverse 1999 tier list', '重返未來強度榜', '重返未来强度榜', '1999强度榜']
TEAMS_ALIASES = ['配队', 'Reverse 1999 teams', '重返未來配隊', '重返未来配队']
CREATORS = {  # creators' names as their channels write them; zh-tw converts the characters only
    '春风满马': {'zh-tw': '春風滿馬'},
    '欧米嘉·风焰': {'zh-tw': '歐米嘉·風焰'},
    '绝不是dd': {'zh-tw': '絕不是dd'},
    '雪霁霁_': {'zh-tw': '雪霽霽_'},
    '问就是操作解决': {'zh-tw': '問就是操作解決'},
}
KO_JOSA = {p: pair for pair in (('은', '는'), ('이', '가'), ('을', '를'), ('과', '와'), ('이나', '나')) for p in pair}
PH = r'\{(arc|psy):([^}]+)\}'


def creator(name, lang):
    return CREATORS.get(name, {}).get(lang, name)


def die(msg):
    raise SystemExit(f'records/community: {msg}')


def norm(s):
    return re.sub(r'[\s·・.「」『』]', '', s)


def page_title(path):
    for line in open(path, encoding='utf-8'):
        if line.startswith('title: '):
            return json.loads(line[7:].strip()) if line[7:].strip().startswith('"') else line[7:].strip()
    raise SystemExit(f'no title in {path}')


class Names:
    """The site's names of arcanists and Psychubes in each language."""

    def __init__(self):
        arcs = json.load(open(os.path.join(ROOT, 'records', 'arcanists.json'), encoding='utf-8'))['arcanists']
        self.order = [a['slug'] for a in arcs]
        self.afflatus = {a['slug']: a['afflatus'] for a in arcs}
        self.euphoria = {a['slug'] for a in arcs if a.get('euphoria')}  # arcanists the game gives a Euphoria
        self.arcs, self.arc_by = {}, {}
        for a in arcs:
            # An arcanist new in the mainland data may have no name in a language yet; arc() stops on one a claim names.
            self.arcs[a['slug']] = {lang: UNOFFICIAL.get(a['slug'], {}).get(lang) or a['names'].get(REC_LANG[lang]) for lang in LANGS}
            self.arcs[a['slug']]['zh-cn'] = a['names']['zh-CN']
            for key in (a['slug'], a['names']['en'], self.arcs[a['slug']]['zh-tw'], a['names']['zh-CN']):
                if key:
                    self.arc_by[norm(key)] = a['slug']
        self.pages = {a['slug'] for a in arcs if os.path.exists(os.path.join(DOCS, 'arcanists', a['slug'] + '.md'))}
        self.psys, self.psy_by = {}, {}
        for f in sorted(os.listdir(os.path.join(DOCS, 'psychubes'))):
            if not f.endswith('.md') or f == 'index.md':
                continue
            slug = f[:-3]
            n = {lang: page_title(os.path.join(DOCS, PREFIX[lang] + 'psychubes', f)) for lang in LANGS}
            n['zh-cn'] = page_title(os.path.join(DOCS, 'zh-cn', 'psychubes', f))
            self.psys[slug] = n
            for key in (slug, n['en'], n['zh-tw'], n['zh-cn']):
                self.psy_by[norm(key)] = slug

    def arc(self, name):
        slug = self.arc_by.get(norm(name))
        if not slug:
            die(f'unknown arcanist {name!r}')
        if None in self.arcs[slug].values():
            die(f"{name!r} has no name in {[k for k, v in self.arcs[slug].items() if v is None]}: add it to UNOFFICIAL in pipeline/scaffold.py")
        return slug

    def psy(self, name):
        slug = self.psy_by.get(norm(name))
        if not slug:
            die(f'unknown Psychube {name!r}')
        return slug


def make_fill(names, wrap=None):
    """fill(text, lang): {arc:X} and {psy:X} in a sentence -> that name in the page's language;
    wrap(kind, slug, name, lang), where given, turns the name into a link."""

    def fill(text, lang):
        """{arc:X} and {psy:X} in a claim's sentence -> that name in the page's language."""
        def plain(m):
            return (names.arcs[names.arc(m.group(2))] if m.group(1) == 'arc' else names.psys[names.psy(m.group(2))])[lang]

        def one(m):
            if not wrap:
                return plain(m)
            slug = names.arc(m.group(2)) if m.group(1) == 'arc' else names.psy(m.group(2))
            return wrap(m.group(1), slug, plain(m), lang)
        if lang == 'ko':  # a particle right after a name follows the Korean name's last syllable
            def josa(m):
                name, shown, p = plain(m), one(m), m.group(3)
                last = name.rstrip(')）]」』\'" ')[-1:]
                if not ('가' <= last <= '힣'):
                    return shown + p
                jong = (ord(last) - 0xAC00) % 28
                if p in ('로', '으로'):
                    return shown + ('로' if jong in (0, 8) else '으로')  # 8: ㄹ
                pair = KO_JOSA[p]
                return shown + (pair[0] if jong else pair[1])
            text = re.sub(PH + r'(은|는|이나|이|가|을|를|과|와|으로|로|나)(?![가-힣])', josa, text)
        out = re.sub(PH, one, text)
        if re.search(r'[{}]', out):
            die(f'a brace left in {text!r}')
        return out
    return fill


def check_langs(c, key):
    if key in c and set(c[key]) != TEXT_LANGS:
        die(f"{key} needs exactly {sorted(TEXT_LANGS)} (zh-cn comes from scripts/to-zh-cn.py): {json.dumps(c, ensure_ascii=False)[:120]}")


def validate(claims, sources, names, fill):
    for s in sources.values():
        if s['subject'] not in names.order and s['subject'] not in TOPIC_PAGES:
            die(f"{s['id']}: subject {s['subject']!r} is neither an arcanist of records/arcanists.json nor one of {TOPIC_PAGES}")
        if s['subject'] not in TOPIC_PAGES:
            names.arc(s['subject'])  # it has a name in every language
        if s['subject'] == 'tier-list':
            if not s.get('scale') or len(set(s['scale'])) != len(s['scale']):
                die(f"{s['id']}: a tier list needs its scale, the creator's tiers best first")
            for key in ('conditions', 'caveat'):
                if set(s.get(key) or {}) != TEXT_LANGS:
                    die(f"{s['id']}: a tier list needs {key} in {sorted(TEXT_LANGS)}")
    for c in claims:
        if c.get('source') not in sources:
            die(f"unknown source {c.get('source')!r}")
        s = sources[c['source']]
        if sum(k in c for k in ('at', 'reply')) != 1:
            die(f'a claim needs one of at, reply: {json.dumps(c, ensure_ascii=False)[:120]}')
        if 'at' in c and not isinstance(c['at'], int):
            die(f"at is a whole number of seconds: {c['at']!r}")
        if 'at' in c and not 0 <= c['at'] < 6 * 3600:
            die(f"at {c['at']} is not a second of a video (a comment id belongs in reply)")
        if 'at' in c and isinstance(s.get('seconds'), int) and not c['at'] < s['seconds']:
            die(f"at {c['at']} is outside {s['id']}, which lasts {s['seconds']} s")
        kind = c.get('kind')
        if kind not in KINDS:
            die(f'unknown kind {kind!r}')
        if (kind == 'tier') != (s['subject'] == 'tier-list'):
            die(f"tier claims belong to a tier-list source and only there: {json.dumps(c, ensure_ascii=False)[:120]}")
        if s['subject'] == 'teams' and kind not in TEAM_KINDS:
            die(f"a source of the teams page holds only {TEAM_KINDS}: {json.dumps(c, ensure_ascii=False)[:120]}")
        for key in ('text', 'value', 'cond', 'note', 'label'):
            if c.get(key) is not None and kind != 'tier':  # a tier's value is the creator's tier, in no language
                check_langs(c, key)
        keys = {t['key'] for t in claims if t['kind'] == 'team' and t['source'] == c['source']}
        if kind == 'tier':
            c['slug'] = names.arc(c.get('arcanist', ''))
            if c.get('value') not in s['scale']:
                die(f"tier of {c['arcanist']}: {c.get('value')!r} is not on the scale of {s['id']}")
            if sum(1 for x in claims if x['source'] == c['source'] and x.get('kind') == 'tier' and x.get('arcanist') and names.arc(x['arcanist']) == c['slug']) > 1:
                die(f"{s['id']} rates {c['arcanist']} more than once")
            if not isinstance(c.get('euphoria'), bool):
                die(f"tier of {c['arcanist']} in {s['id']}: euphoria is true or false (whether the card carries 「狂」)")
            if c['euphoria'] and c['slug'] not in names.euphoria:
                die(f"tier of {c['arcanist']} in {s['id']}: rated with a Euphoria that records/arcanists.json does not give it")
        elif kind == 'team':
            if not c.get('key') or not c.get('members'):
                die('a team needs a key (the creator\'s name for it) and members')
            c['slugs'] = [[names.arc(n) for n in slot] for slot in c['members']]
        elif kind == 'build':
            c['slug'] = names.arc(c['arcanist'])
            for p in c.get('psychubes', []):
                names.psy(p)
            if not c.get('psychubes') and not c.get('note'):
                die(f"build of {c['arcanist']}: psychubes or a note")
            if c.get('team') not in keys:
                die(f"build of {c['arcanist']}: {c.get('team')!r} names no team of {c['source']}")
        elif kind == 'gain':
            item = c.get('item', {})
            if 'portray' in item:
                if item['portray'] not in (1, 2, 3, 4, 5):
                    die(f"portray is 1 to 5: {item}")
            elif 'psychube' in item:
                names.psy(item['psychube'])
            else:
                die(f'a gain needs an item (portray or psychube): {c}')
            if 'value' not in c:
                die(f'a gain needs a value: {c}')
        if kind in ('reason', 'tip'):
            topic = c.get('topic', '')
            if topic not in TOPICS and not (topic.startswith('team:') and topic[5:] in keys):
                die(f'unknown topic {topic!r} (one of {TOPICS} or team:<key of a team of the source>)')
            if s['subject'] == 'teams' and not topic.startswith('team'):
                die(f"on the teams page a {kind} is about the teams or one team: {json.dumps(c, ensure_ascii=False)[:120]}")
            if 'text' not in c:
                die(f'{kind} needs text')
        for lang in LANGS:  # every placeholder resolves in every language
            for key in ('text', 'value', 'cond', 'note', 'label'):
                if c.get(key) and kind != 'tier':
                    fill(c[key][lang], lang)


def videos(srcs):
    """The records of one video together, in the order of srcs: a video about two arcanists is two
    records with one address, and a page counts, lists and cites it once."""
    by = {}
    for s in srcs:
        by.setdefault(s['url'], []).append(s)
    return list(by.values())


def yaml_str(s):
    return json.dumps(s, ensure_ascii=False)


def table(head, rows):
    out = ['| ' + ' | '.join(head) + ' |', '| ' + ' | '.join('---' for _ in head) + ' |']
    out += ['| ' + ' | '.join(str(x).replace('|', '／').replace('\n', ' ') for x in r) + ' |' for r in rows]
    return '\n'.join(out) + '\n'


def key_section(lang):
    k = KEYS[lang]
    return [f"## {k['title']}", '', table(k['head'], k['rows']), *[f'- {x}' for x in k['notes']], '']


def key_sources(lang):
    """The source lines of KEY_SOURCES (the global client's files) as the controls page of that language writes them."""
    text = open(os.path.join(DOCS, PREFIX[lang] + 'systems/controls.md'), encoding='utf-8').read()
    found = {u.rsplit('/', 1)[1]: [f'  - title: {t}', f'    url: {u}']
             for t, u in re.findall(r'^  - title: (.+)\n    url: (\S+)$', text, re.M) if 'data-global/' in u}
    return [x for f in KEY_SOURCES for x in found[f]]


def main():
    sources = {s['id']: s for s in json.load(open(os.path.join(REC, 'sources.json'), encoding='utf-8'))['sources']}
    path = os.path.join(REC, 'claims.json')
    claims = json.load(open(path, encoding='utf-8'))['claims'] if os.path.exists(path) else []
    check = sys.argv[1:2] == ['--check']
    if check:
        if len(sys.argv) not in (3, 4):
            raise SystemExit('usage: build_community.py --check <claims.json> [<sources.json>]')
        data = json.load(open(sys.argv[2], encoding='utf-8'))
        claims = data['claims'] if isinstance(data, dict) else data
        if len(sys.argv) == 4:  # sources not yet in records/community/sources.json
            more = json.load(open(sys.argv[3], encoding='utf-8'))
            sources.update({s['id']: s for s in (more['sources'] if isinstance(more, dict) else more)})
    names = Names()

    fill = make_fill(names)

    validate(claims, sources, names, fill)
    if check:
        print(f'claims valid: {len(claims)} in {sys.argv[2]}')
        return

    def newest(cs):
        """The claims of the guides for the version of the newest guide (versions such as S01 do not sort as numbers)."""
        top = max((sources[c['source']] for c in cs), key=lambda s: s['published'])['version']
        return [c for c in cs if sources[c['source']]['version'] == top]

    subjects = [s for s in names.order if any(sources[c['source']]['subject'] == s for c in claims)]

    def topic_srcs(topic):
        """The sources a topic page shows: those of the newest version that has one, and of a tier
        list only each creator's latest (a second-half list replaces the same creator's first)."""
        mine = [x for x in sources.values() if x['subject'] == topic and any(c['source'] == x['id'] for c in claims)]
        if not mine:
            return []
        top = max(mine, key=lambda x: x['published'])['version']
        mine = [x for x in mine if x['version'] == top]
        if topic == 'tier-list':
            mine = [x for x in mine if x['published'] == max(y['published'] for y in mine if y['creator'] == x['creator'])]
        return sorted(mine, key=lambda x: x['published'], reverse=True)
    tier_srcs, team_srcs = topic_srcs('tier-list'), topic_srcs('teams')
    shown_srcs = {}
    for lang in LANGS:
        t, p = T[lang], PREFIX[lang]
        subj_srcs = {}

        def who(s):
            return t['sep'].join([creator(s['creator'], lang)] + [creator(x, lang) for x in s.get('with', [])])

        def link(s):
            """The address a page links for a source: the YouTube upload where there is one."""
            return (s.get('mirror') or s)['url']

        def name_arc(slug, linked=True):
            n = names.arcs[slug][lang]
            return f'[{n}](/{p}arcanists/{slug}/)' if linked and slug in names.pages else n

        def paren(a, b):
            return t['paren'].format(a=a, b=b)

        def platforms(srcs):
            ps = sorted({x['platform'] for x in srcs} | {x['mirror']['platform'] for x in srcs if x.get('mirror')}, key=lambda x: VIDEO.index(x))
            return ' and '.join(ps) if lang == 'en' and len(ps) == 2 else t['sep'].join(ps)

        def applies(srcs):
            vs = sorted({s['version'] for s in srcs}, key=lambda v: min(s['published'] for s in srcs if s['version'] == v))
            dates = sorted(s['published'] for s in srcs)
            one, two = DATES[lang]
            # More than three versions are given as the range from the first to the last.
            versions = (t['sep'].join(VERSION_WORD[lang].format(v=v) for v in vs) if len(vs) <= 3
                        else t['range'].format(a=vs[0], b=vs[-1]))
            return t['applies'].format(
                versions=versions,
                server=t['sep'].join(t[x] for x in sorted({s['server'] for s in srcs})),
                n=len(videos(srcs)), s='' if len(videos(srcs)) == 1 else 's', platforms=platforms(srcs),
                creators=t['sep'].join(dict.fromkeys(creator(x, lang) for s in srcs for x in [s['creator']] + s.get('with', []))),
                dates=(one.format(a=dates[0]) if dates[0] == dates[-1] else two.format(a=dates[0], b=dates[-1])),
                read=t['sep'].join(sorted({s['read'] for s in srcs})))

        def described(key, names_, srcs, **kw):
            """A description that names the creators, or counts them where the names would pass its limit."""
            text = t[key].format(creators=names_, **kw)
            # Match JavaScript String.length in check-dist.mjs, including emoji in names.
            if len(text.encode('utf-16-le')) // 2 <= DESC_MAX[lang]:
                return text
            n = len({x for s in srcs for x in [s['creator'], *s.get('with', [])]})
            count = '1 creator' if lang == 'en' and n == 1 else t['creators_n'].format(n=n)
            return t[key].format(creators=count, **kw).replace('： ', '：')

        def front(title, desc, appl, caveat, srcs, aliases, more=()):
            fm = ['---', f'title: {yaml_str(title)}', f'description: {yaml_str(desc)}', 'aliases:']
            fm += [f'  - {yaml_str(a)}' for a in aliases if a != title]
            fm += [f'appliesTo: {yaml_str(appl)}', f"lastVerified: {max(s['read'] for s in srcs)}", f'caveat: {yaml_str(caveat)}', 'sources:']
            for s, *_ in videos(srcs):
                for x in ([s['mirror']] if s.get('mirror') else []) + [s]:
                    fm += [f"  - title: {yaml_str(t['src_title'].format(title=x['title'], platform=x['platform'], creator=who(s), date=x['published']))}", f"    url: {x['url']}"]
            return fm + [*more, '---', '']

        def write(rel, fm, body):
            out = os.path.join(DOCS, p + 'community', rel)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w', encoding='utf-8').write('\n'.join(fm + [body.rstrip('\n'), '']))

        def at(c):
            return (1 if 'reply' in c else 0, c.get('at', 0))

        def label(c):
            return t['reason'] if c['kind'] == 'reason' else t['tip']

        def gains(mine, head, which):
            rows = sorted([c for c in mine if c['kind'] == 'gain' and which in c['item']], key=lambda c: (c['item'].get('portray', 0), at(c)))
            if not rows:
                return []
            def item(i):
                return t['portray_n'].format(n=i['portray']) if 'portray' in i else names.psys[names.psy(i['psychube'])][lang]
            # At most GAIN_ROWS rows to a table: a readability-style extractor takes one long
            # table of figures for the whole article and drops the answer line (check-dist.mjs).
            head_row = [t['item'], t['gain'].format(who=head()), t['cond']]
            cells = [[item(c['item']), fill(c['value'][lang], lang), fill(c['cond'][lang], lang) if c.get('cond') else '—'] for c in rows]
            return [table(head_row, cells[i:i + GAIN_ROWS]) for i in range(0, len(cells), GAIN_ROWS)]

        def tips(mine, head, topic):
            rows = sorted([c for c in mine if c.get('topic') == topic], key=at)
            return [table(['', head()], [[label(c), fill(c['text'][lang], lang)] for c in rows])] if rows else []

        def part(key, mine, head):
            if key in ('portray', 'psychube'):
                return gains(mine, head, key) + tips(mine, head, key)
            if key != 'teams':
                return tips(mine, head, key)
            out = tips(mine, head, 'teams')
            for tm in sorted([c for c in mine if c['kind'] == 'team'], key=at):
                k = tm['key']
                rows = [[t['members'], ' + '.join(t['or_'].join(name_arc(x) for x in slot) for slot in tm['slugs'])]]
                if tm.get('note'):
                    rows.append([t['note'], fill(tm['note'][lang], lang)])
                rows += [[label(c), fill(c['text'][lang], lang)] for c in sorted([c for c in mine if c.get('topic') == 'team:' + k], key=at)]
                heading = fill(tm['label'][lang], lang) if tm.get('label') else t['sep'].join(names.arcs[x[0]][lang] for x in tm['slugs'])
                out += [f'### {heading}', '', table(['', head()], rows)]
                flat = [x for sl in tm['slugs'] for x in sl]
                builds = sorted([c for c in mine if c['kind'] == 'build' and c['team'] == k], key=lambda c: (flat.index(c['slug']) if c['slug'] in flat else 99, at(c)))
                if builds:
                    note = any(c.get('note') for c in builds)
                    brows = [[names.arcs[c['slug']][lang], t['or_'].join(names.psys[names.psy(x)][lang] for x in c.get('psychubes', [])) or '—']
                             + ([fill(c['note'][lang], lang) if c.get('note') else '—'] if note else []) for c in builds]
                    out += [table([t['arcanist'], t['psy'].format(who=head())] + ([t['note']] if note else []), brows)]
            return out

        for subj in subjects:
            cs = newest([c for c in claims if sources[c['source']]['subject'] == subj])
            srcs = sorted({c['source']: sources[c['source']] for c in cs}.values(), key=lambda s: s['published'], reverse=True)

            body = []
            for key in TOPICS:
                got = []
                for s in srcs:
                    linked = []

                    def head(s=s, linked=linked):
                        """The source's name for a table header: a link the first time in a part (h2)."""
                        if linked:
                            return who(s)
                        linked.append(True)
                        return f"[{who(s)}]({link(s)})"
                    got += part(key, [c for c in cs if c['source'] == s['id']], head)
                if got:
                    body += [f"## {t[key]}", ''] + got
            plays = any(c.get('topic') == 'play' for c in cs)
            if plays:
                body = key_section(lang) + body
            name = names.arcs[subj][lang]
            titles = [T[x]['title'].format(name=names.arcs[subj][x]) for x in LANGS] + [T['zh-tw']['title'].format(name=names.arcs[subj]['zh-cn'])]
            # Who judged the arcanist and in which version (a guide page holds one), not the page's parts:
            # a list of the parts says what the page covers, which the prose rubric refuses.
            by = list(dict.fromkeys(who(s) for s in srcs))
            by = ' and '.join(filter(None, [', '.join(by[:-1]), by[-1]])) if lang == 'en' else t['sep'].join(by)
            desc = described('desc', by, srcs, name=name, v=srcs[0]['version'])
            fm = front(t['title'].format(name=name), desc, applies(srcs), t['caveat'], srcs, list(dict.fromkeys(titles)), key_sources(lang) if plays else ())
            write(f'{subj}.md', fm, '\n'.join(body))
            for s in srcs:
                shown_srcs[s['id']] = s
            subj_srcs[subj] = srcs

        # ---- the tier list: one column per list, rows in the arcanist list's order
        if tier_srcs:
            ids = {s['id'] for s in tier_srcs}
            by = {(c['source'], c['slug']): c for c in claims if c['kind'] == 'tier' and c['source'] in ids}
            rated = [x for x in names.order if any(k[1] == x for k in by)]
            # Each list's header links its chart at the second its claims cite.
            heads = [t['tier'].format(who=f"[{who(s)}]({s['url']}?t={next(c for c in claims if c['source'] == s['id'])['at']})") for s in tier_srcs]
            def cell(c):
                return t['tier_euph'].format(v=c['value']) if c['euphoria'] else c['value']
            rows = [[name_arc(x)] + [cell(by[(s['id'], x)]) if (s['id'], x) in by else '—' for s in tier_srcs] for x in rated]
            cond_rows = [[f"[{who(s)}]({s['url']})", s['conditions'][lang], t['sep'].join(s['scale'])] for s in tier_srcs]
            body = [f"## {t['tiers']}", '', table([t['arcanist'], *heads], rows),
                    f"## {t['conditions']}", '', table([t['creator'], t['cond'], t['scale']], cond_rows)]
            desc = described('tier_desc', t['sep'].join(dict.fromkeys(who(s) for s in tier_srcs)), tier_srcs, v=tier_srcs[0]['version'], n=len(rated))
            scales = t['sep'].join(t['tier_scale'].format(who=who(s), k=len(s['scale']), a=s['scale'][0], b=s['scale'][-1]) for s in tier_srcs)
            # One list: its own caveat (what its tiers weigh); several: each keeps its scale.
            caveat = tier_srcs[0]['caveat'][lang] if len(tier_srcs) == 1 else t['tier_caveat'].format(scales=scales)
            titles = [T[x]['tier_title'] for x in LANGS] + TIER_ALIASES
            write('tier-list.md', front(t['tier_title'], desc, applies(tier_srcs), caveat, tier_srcs, list(dict.fromkeys(titles))), '\n'.join(body))
            for s in tier_srcs:
                shown_srcs[s['id']] = s

        # ---- the teams page: one section per video, its teams in the video's order
        if team_srcs:
            body, n = [], 0
            for s in team_srcs:
                linked = []

                def head(s=s, linked=linked):
                    if linked:
                        return who(s)
                    linked.append(True)
                    return f"[{who(s)}]({link(s)})"
                mine = [c for c in claims if c['source'] == s['id']]
                n += sum(1 for c in mine if c['kind'] == 'team')
                body += [f"## {t['teams_part'].format(who=who(s), date=s['published'])}", ''] + part('teams', mine, head)
            v = len(videos(team_srcs))
            desc = t['teams_desc'].format(platforms=platforms(team_srcs), n=n, s='' if n == 1 else 's', v=v, vs='' if v == 1 else 's')
            titles = [T[x]['teams_title'] for x in LANGS] + TEAMS_ALIASES
            write('teams.md', front(t['teams_title'], desc, applies(team_srcs), t['teams_caveat'], team_srcs, list(dict.fromkeys(titles))), '\n'.join(body))
            for s in team_srcs:
                shown_srcs[s['id']] = s

        # ---- index: the topic pages, the guide pages by Afflatus, then the sources shown
        rank = list(TOPIC_PAGES) + names.order
        srcs = sorted(shown_srcs.values(), key=lambda s: (rank.index(s['subject']), s['published']))
        topics = [x for x, on in (('tier-list', tier_srcs), ('teams', team_srcs)) if on]
        topic_title = {'tier-list': t['tier_title'], 'teams': t['teams_title']}

        def subj_link(subj):
            return f"[{topic_title[subj] if subj in TOPIC_PAGES else names.arcs[subj][lang]}](/{p}community/{subj}/)"
        def video_cell(s):
            video = f"[{(s.get('mirror') or s)['title']}]({link(s)})"
            if s.get('mirror'):
                video = paren(video, f"[{s['platform']}]({s['url']})")
            return video

        def source_tables(srcs):
            # Readability can select one long tbody instead of the article. Split after
            # grouping by video so its mirrors and all its subjects stay on one row.
            head = [t['creator'], t['video'], t['published'], t['server'], t['version'], t['subject']]
            rows = [[who(v[0]), video_cell(v[0]), v[0]['published'], t[v[0]['server']], VERSION_WORD[lang].format(v=v[0]['version']),
                     t['sep'].join(subj_link(s['subject']) for s in v)] for v in videos(srcs)]
            return [table(head, rows[i:i + SOURCE_ROWS]) for i in range(0, len(rows), SOURCE_ROWS)]

        # ---- one index page per Afflatus: its guide pages, then their sources
        aff_titles = {}
        for aff in AFFLATUS:
            mine = [x for x in subjects if aff in TWO.get(names.afflatus[x], (names.afflatus[x],))]
            if not mine:
                continue
            a = SITE_L[lang]['afflatus'][aff]
            aff_titles[aff] = t['aff_title'].format(a=a)
            asrcs = sorted({s['id']: s for x in mine for s in subj_srcs[x]}.values(), key=lambda s: (names.order.index(s['subject']), s['published']))
            abody = [f"- [{t['title'].format(name=names.arcs[x][lang])}](/{p}community/{x}/)" for x in mine] + ['']
            abody += [f"## {t['sources']}", '', *source_tables(asrcs)]
            n = len(mine)
            adesc = t['aff_desc'].format(a=a, n=n, s='' if n == 1 else 's', v=len(videos(asrcs)), vs='' if len(videos(asrcs)) == 1 else 's', platforms=platforms(asrcs))
            # The Simplified Chinese title, which scripts/to-zh-cn.py writes, is an alias of every language.
            atitles = [T[x]['aff_title'].format(a=SITE_L[x]['afflatus'][aff]) for x in LANGS] + [ZH_CN_AFF_TITLE.format(a=ZH_CN_AFF[aff])]
            write(f'{aff.lower()}.md', front(aff_titles[aff], adesc, applies(asrcs), t['idx_caveat'], asrcs, list(dict.fromkeys(atitles))), '\n'.join(abody))
        # The topic pages lead the list of the arcanists' pages: a tier list rates arcanists, a team is of arcanists.
        body = [f"## {t['arcanists']}", '', *[f"- [{topic_title[x]}](/{p}community/{x}/)" for x in topics],
                *[f"- [{aff_titles[a]}](/{p}community/{a.lower()}/)" for a in AFFLATUS if a in aff_titles], '']
        body += [f"## {t['sources']}", '', *source_tables(srcs)]
        n = len(subjects)
        desc = t['idx_desc'].format(n=n, s='' if n == 1 else 's', v=len(videos(srcs)), vs='' if len(videos(srcs)) == 1 else 's', platforms=platforms(srcs))
        titles = [T[x]['section'] for x in LANGS] + INDEX_ALIASES
        fm = front(t['section'], desc, applies(srcs), t['idx_caveat'], srcs, list(dict.fromkeys(titles)))
        write('index.md', fm, '\n'.join(body))
    # The sidebar lists the topic pages, then the guide pages by Afflatus, after the index (src/lib/sidebar.mjs reads this file).
    by_aff = {aff: [x for x in subjects if aff in TWO.get(names.afflatus[x], (names.afflatus[x],))] for aff in AFFLATUS}
    side = {'topics': [x for x, on in (('tier-list', tier_srcs), ('teams', team_srcs)) if on], **{a: v for a, v in by_aff.items() if v}}
    open(os.path.join(ROOT, 'src', 'community-guides.json'), 'w', encoding='utf-8').write(json.dumps(side) + '\n')
    print('community pages written:', len(LANGS), 'languages,', len(subjects), 'guide pages,', len(side['topics']), 'topic pages,', len(claims), 'claims')


if __name__ == '__main__':
    main()
