"""Garment pages: the garments of each route with their latest price and sale window, and the gallery.

  python3 -I pipeline/garments.py check            the counts and the placement of every garment, no page written
  python3 -I pipeline/garments.py write [lang ...]  the pages in en, zh-tw, ja, ko (default all four), after check

Writes src/content/docs/{,zh-tw/,ja/,ko/}garments/: the overview (index.md: counts by route and
client, the gallery's collections, the garments out on the mainland service only), store.md
(gainApproach 2), pass.md (4, the Roar Jukebox), events.md (3, 5 or an activity id) and sets.md
(the Garment Gallery). zh-cn: scripts/to-zh-cn.py skips garments/ and calls write_zh_cn(), which
writes the same pages with the mainland client's names and the Traditional labels converted, and
rewrites the Garments row of the zh-cn arcanist pages with the mainland names. The arcanist pages'
Garments row is written by pipeline/scaffold.py (garment_row() here). No page per garment, no art.

The data, as the client reads it (re1999-data at the pinned commits):
  A garment is a skin.json row whose gainApproach is neither 0 (Init, the default) nor 1 (Rank, the
  Insight garment) (CharacterEnum.SkinGainApproach: 2 Store, 3 Activity, 4 BPReward, 5 Permanent; any
  other value is an activity id, CharacterSkinSwitchRightView). Its name is characterSkin, as the
  dressing room shows it (CharacterSkinLeftView); `name` is wrong for one row (301703 holds Charlie).
  The global client also has four empty rows (gainApproach 0, characterId 0) for garments the mainland
  sells: they are not garments of the global client.
  Sale: store_goods.json rows whose product is 5#<skin id>#1. cost and cost2 are two ways to pay
  (StoreGoodsMO.getAllCostInfo; `2#<currency id>#<amount>`); onlineTime and offlineTime the window. A
  garment has the rows of the sales the client still lists, usually one: its latest, not its first
  release. Store garments sell in store 510 (store_entrance 500, the Garment Shop), Roar Jukebox
  garments in 801 (Miracle Mart, New Wonders), event garments in 802 (Rewards Revisited). The window
  times are UTC+8: the client's discount items that expire with a window give its end with (UTC+8)
  (item.json 622204, 622206 to 622214 in either client).
  Gallery: handbook_skin_high (collections, sorted by order then id) and handbook_skin_low (sets,
  `highId`); only sets with show 1 hold garments in the gallery (HandbookConfig._initSkinSuitParam);
  the gallery's list puts them in id order (HandbookSkinView._getDropDisplayCfgList) and shows the
  sets with show 0 as one slot titled Coming Soon (skinhandbook_lock_suit). A set's garments are
  skinContain in order.
check() compares the counts with EXPECT and fails on any change, so that a new build is read again.
"""
import collections
import functools
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gamedata as g  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'src' / 'content' / 'docs'
VERIFIED = '2026-12-10'
LANGS = ['en', 'zh-tw', 'ja', 'ko']
GLK = {'en': 'en', 'zh-tw': 'zh-TW', 'ja': 'ja', 'ko': 'ko'}
LIMIT = {'en': 110, 'zh-tw': 70, 'zh-cn': 70, 'ja': 70, 'ko': 70}
ROUTES = ('store', 'pass', 'events')
STORE = {'store': '510', 'pass': '801', 'events': '802'}
# Counts read on 2026-12-10 at the pinned builds; check() fails when the tables give others.
EXPECT = {
	'cn': {'store': 89, 'pass': 32, 'events': 46, 'events by kind': {'activity id': 29, 'Activity': 16, 'Permanent': 1}},
	'gl': {'store': 82, 'pass': 30, 'events': 37},
	'mainland only': 18, 'placeholders': [300604, 302306, 304104, 308005],
	'collections': {'cn': 13, 'gl': 12}, 'sets': {'cn': 31, 'gl': 27}, 'not in a set': {'cn': 14, 'gl': 19},
}
FILES = 'skin.json, store_goods.json, store_entrance.json, currency.json, activity.json, handbook_skin_high.json, handbook_skin_low.json, item.json, language_coder.json'
LUA_DIR = 'data/lua/modules/logic/'
LUA = {
	'route': ['character/defines/CharacterEnum.lua', 'characterskin/view/CharacterSkinSwitchRightView.lua', 'characterskin/view/CharacterSkinLeftView.lua'],
	'sale': ['store/model/StoreGoodsMO.lua'],
	'gallery': ['handbook/config/HandbookConfig.lua', 'handbook/view/HandbookSkinView.lua'],
}
# The shops' names: store_entrance.json rows (500 the Garment Shop, 800 the Miracle Mart and its
# shelves 801 New Wonders and 802 Rewards Revisited). The Roar Jukebox: the global client's
# language_10022144; the mainland client names it in its rule text (language_coder bp_rule).
ENTRANCE = {'shop': 500, 'mart': 800, 'new': 801, 'revisited': 802}
JUKEBOX = {'gl': 'language_10022144', 'cn': '吼吼点唱机'}
_CONV = None  # the zh-tw -> zh-cn converter of scripts/to-zh-cn.py, set by write_zh_cn()


# ---------------------------------------------------------------- data

def ws(s):
	return re.sub(r'\s+', ' ', g.clean(s or '')).strip()


@functools.cache
def arcanists():
	return {a['id']: a for a in json.loads((ROOT / 'records' / 'arcanists.json').read_text())['arcanists']}


def tab(key, table):
	return g.cn(table) if key == 'cn' else g.gl(table)


@functools.cache
def garments(key):
	"""{skin id: row} of the garments of one client, in id order."""
	return {r['id']: r for r in sorted(tab(key, 'skin'), key=lambda r: r['id']) if r['gainApproach'] not in (0, 1)}


def route(row):
	return {2: 'store', 4: 'pass'}.get(row['gainApproach'], 'events')


def kind(row):
	return {3: 'Activity', 5: 'Permanent'}.get(row['gainApproach'], 'activity id')


@functools.cache
def sales(key):
	"""{skin id: [(start, end, cost, cost2, store)]} from store_goods, by start, duplicates merged."""
	out = collections.defaultdict(list)
	for r in tab(key, 'store_goods'):
		p = r['product'].split('#')
		if p[0] != '5':
			continue
		assert len(p) == 3 and p[2] == '1', r['product']
		s = (r['onlineTime'], r['offlineTime'], r['cost'], r['cost2'], r['storeId'])
		if s not in out[int(p[1])]:
			out[int(p[1])].append(s)
	return {k: sorted(v) for k, v in out.items()}


@functools.cache
def gallery(key):
	"""[(collection row, [(set row, [skin id])])] in gallery order; and {skin id: 'soon'} for the
	garments only in a Coming Soon set."""
	low = tab(key, 'handbook_skin_low')
	out = []
	for h in sorted(tab(key, 'handbook_skin_high'), key=lambda r: (r['order'], r['id'])):
		if not h['show']:
			continue
		sets = sorted((s for s in low if s['highId'] == h['id'] and s['show'] == 1 and s['skinContain']), key=lambda s: s['id'])
		out.append((h, [(s, [int(x) for x in s['skinContain'].split('|')]) for s in sets]))
	shown = {i for _, sets in out for _, ids in sets for i in ids}
	soon = {int(x) for s in low if s['show'] != 1 and s['skinContain'] for x in s['skinContain'].split('|')} - shown
	return out, soon


def in_set(key):
	out = {}
	for h, sets in gallery(key)[0]:
		for s, ids in sets:
			for i in ids:
				assert i not in out, f'{key}: garment {i} in two sets'
				out[i] = s['id']
	return out


def mainland_only():
	return [i for i in garments('cn') if i not in garments('gl')]


# ---------------------------------------------------------------- check

def check():
	"""The counts of EXPECT, the clients' agreement on each garment's route, and the placement of
	every garment: once on the route pages and once on the gallery page, per client."""
	errors = []
	cn, gl = garments('cn'), garments('gl')
	if set(gl) - set(cn):
		errors.append(f'garments in the global client only: {sorted(set(gl) - set(cn))}')
	for key, rows in (('cn', cn), ('gl', gl)):
		c = collections.Counter(route(r) for r in rows.values())
		for r in ROUTES:
			if c[r] != EXPECT[key][r]:
				errors.append(f'{key}: {c[r]} {r} garments, expected {EXPECT[key][r]}')
	if JUKEBOX['cn'] not in coder('bp_rule', 'cn'):
		errors.append('the mainland rule text of the Roar Jukebox no longer names it ' + JUKEBOX['cn'])
	for k, sid in ENTRANCE.items():
		if not g.cn_row('store_entrance', sid) or not g.gl_row('store_entrance', sid):
			errors.append(f'store_entrance {sid} ({k}) is missing')
	ks = collections.Counter(kind(r) for r in cn.values() if route(r) == 'events')
	if dict(ks) != EXPECT['cn']['events by kind']:
		errors.append(f'cn: event garments by kind {dict(ks)}')
	only = mainland_only()
	if len(only) != EXPECT['mainland only']:
		errors.append(f'{len(only)} mainland-only garments, expected {EXPECT["mainland only"]}')
	holders = [i for i in only if g.gl_row('skin', i)]
	if holders != EXPECT['placeholders']:
		errors.append(f'global rows of mainland-only garments: {holders}')
	for i in holders:
		r = g.gl_row('skin', i)
		if r['gainApproach'] != 0 or r['characterId'] != 0 or r['characterSkin'] or r['skinDescription']:
			errors.append(f'global row {i} is no longer an empty row')
	for i in gl:
		if route(cn[i]) != route(gl[i]) or cn[i]['gainApproach'] != gl[i]['gainApproach']:
			errors.append(f'{i}: the clients give gainApproach {cn[i]["gainApproach"]} and {gl[i]["gainApproach"]}')
		if cn[i]['characterId'] != gl[i]['characterId']:
			errors.append(f'{i}: the clients give another arcanist')
	for key, rows in (('cn', cn), ('gl', gl)):
		for i, r in rows.items():
			if r['characterId'] not in arcanists():
				errors.append(f'{key} {i}: arcanist {r["characterId"]} not in records/arcanists.json')
			for s in sales(key).get(i, []):
				if s[4] != STORE[route(r)]:
					errors.append(f'{key} {i}: sold in store {s[4]}, not {STORE[route(r)]}')
				if not re.fullmatch(r'2#\d+#\d+', s[2]) or not re.fullmatch(r'(2#\d+#\d+)?', s[3]):
					errors.append(f'{key} {i}: cost {s[2]} / {s[3]} is not one currency amount')
				for c in (s[2], s[3]):
					if c and not (g.cn_row if key == 'cn' else g.gl_row)('currency', int(c.split('#')[1])):
						errors.append(f'{key} {i}: currency {c} not in currency.json')
			if route(r) == 'store' and i not in sales(key):
				errors.append(f'{key} {i}: a store garment with no store_goods row')
		col, sets = gallery(key)[0], in_set(key)
		if len(col) != EXPECT['collections'][key] or sum(len(s) for _, s in col) != EXPECT['sets'][key]:
			errors.append(f'{key}: {len(col)} collections, {sum(len(s) for _, s in col)} sets')
		outside = [i for i in rows if i not in sets]
		if len(outside) != EXPECT['not in a set'][key]:
			errors.append(f'{key}: {len(outside)} garments in no set, expected {EXPECT["not in a set"][key]}')
		if set(sets) - set(rows):
			errors.append(f'{key}: a set holds what is not a garment: {sorted(set(sets) - set(rows))}')
	# Placement on the pages, as the writers lay them out (the same functions).
	placed = collections.Counter(i for r in ROUTES for i in route_rows(r))
	if set(placed) != set(cn) or any(n != 1 for n in placed.values()):
		errors.append('the route pages do not hold every garment once')
	on_sets = collections.Counter(i for _, sets in gallery('cn')[0] for _, ids in sets for i in ids) + collections.Counter(outside_rows())
	if set(on_sets) != set(cn) or any(n != 1 for n in on_sets.values()):
		errors.append('the gallery page does not hold every garment once')
	# The profile pages list no garment the global client lacks (its empty rows have characterId 0).
	import profile
	for i in only:
		a = arcanists()[cn[i]['characterId']]
		if a['inGlobal'] and any(s['id'] == i for s in (profile.model(a) or {}).get('skins', [])):
			errors.append(f'{a["slug"]}: the profile page lists the mainland-only garment {i}')
	return errors


# ---------------------------------------------------------------- labels

L = {
	'en': dict(dir='', sep=', ', semi='; ', or_=' or ', num='{:,}', span='{a} to {b}', none='—',
		titles={'index': 'Garments', 'store': 'Garment Shop', 'pass': 'Roar Jukebox garments', 'events': 'Event garments', 'sets': 'Garment Gallery'},
		other=['Skins', 'Outfits'],
		routes={'store': 'Garment Shop', 'pass': 'Roar Jukebox', 'events': 'Events'},
		cols=dict(garment='Garment', arcanist='Arcanist', event='Event', cn_price='Mainland price', cn_win='Mainland sale window (UTC+8)',
			gl_price='Global price', gl_win='Global sale window (UTC+8)', route='Route', cn='Mainland China client', gl='Global client', total='Total',
			collection='Collection', set='Set', members='Garments', where='Gallery', lacks='Not in the global client\'s set'),
		count='{s} sets, {n} garments', count1='1 set, {n} garments', whole='the whole set',
		h_gallery='Garment Gallery', h_only='Mainland China client only', h_outside='Not in a set', h_global='Global client',
		desc=dict(
			index=['The mainland China client of Reverse: 1999 has {n} garments (skins) besides default and Insight ones; the global client has {g}.',
				'Reverse: 1999 has {n} garments (skins) besides default and Insight ones; {g} in the global client.'],
			store=['The Garment Shop is the source of {n} garments in the mainland China client and {g} in the global client.'],
			pass_=['The Roar Jukebox is the source of {n} garments in the mainland China client and {g} in the global client.'],
			events=['Events are the source of {n} garments in the mainland China client and {g} in the global client.'],
			sets=['The Garment Gallery has {c} collections of {s} sets in the mainland China client, {gc} of {gs} in the global one.',
				'The Garment Gallery has {c} collections of {s} sets in the mainland China client, {gc} of {gs} globally.']),
		cav=dict(
			index='Many Roar Jukebox and event garments were also sold later in the Miracle Mart.',
			sale='Each price and sale window is the latest {shop} listing that each client holds, not the garment\'s first release.',
			sets='A set can hold fewer garments in the global client than in the mainland China client, and some sets are in the mainland client only.'),
		applies='Reverse: 1999, mainland China client {cn} (version {cnv}) and global client {gl} (version {glv})',
		src_cn='re1999-data, mainland client {cn}: {f}', src_gl='re1999-data-global, global client {gl}: {f} and the text in each language',
		src_lua='re1999-data, mainland client {cn}: {f}', row='Garments'),
	'zh-tw': dict(dir='zh-tw/', sep='、', semi='；', or_='或', num='{:,}', span='{a} 至 {b}', none='—',
		titles={'index': '衣著', 'store': '衣著風尚', 'pass': '吼吼點唱機衣著', 'events': '活動衣著', 'sets': '衣著圖鑒'},
		other=['皮膚', '造型'],
		routes={'store': '衣著風尚', 'pass': '吼吼點唱機', 'events': '活動'},
		cols=dict(garment='衣著', arcanist='神秘學家', event='活動', cn_price='中國大陸版價格', cn_win='中國大陸版販售期間（UTC+8）',
			gl_price='國際版價格', gl_win='國際版販售期間（UTC+8）', route='取得途徑', cn='中國大陸版用戶端', gl='國際版用戶端', total='合計',
			collection='系列', set='套組', members='衣著', where='圖鑒', lacks='國際版套組沒有的衣著'),
		count='{s} 個套組、{n} 套衣著', whole='整個套組',
		h_gallery='衣著圖鑒', h_only='僅中國大陸版用戶端', h_outside='不在套組中', h_global='國際版用戶端',
		desc=dict(
			index=['重返未來：1999 中國大陸版用戶端除初始與洞悉衣著外有 {n} 套衣著（皮膚），國際版有 {g} 套。',
				'重返未來：1999 除初始與洞悉衣著外有 {n} 套衣著（皮膚），國際版有 {g} 套。'],
			store=['中國大陸版用戶端有 {n} 套衣著來自衣著風尚，國際版用戶端有 {g} 套。'],
			pass_=['中國大陸版用戶端有 {n} 套衣著來自吼吼點唱機，國際版用戶端有 {g} 套。'],
			events=['中國大陸版用戶端有 {n} 套衣著來自活動，國際版用戶端有 {g} 套。'],
			sets=['衣著圖鑒在中國大陸版用戶端有 {c} 個系列、{s} 個套組，國際版有 {gc} 個系列、{gs} 個套組。']),
		cav=dict(
			index='許多吼吼點唱機與活動衣著後來也在驚奇百貨販售。',
			sale='價格與販售期間是各用戶端所存的最近一次{shop}上架，不是衣著首次推出時的。',
			sets='同一套組在國際版用戶端可能比中國大陸版用戶端少幾套衣著，有些套組只在中國大陸版用戶端。'),
		applies='重返未來：1999，中國大陸版用戶端 {cn}（{cnv} 版）與國際版用戶端 {gl}（{glv} 版）',
		src_cn='re1999-data，中國大陸版用戶端 {cn}：{f}', src_gl='re1999-data-global，國際版用戶端 {gl}：{f}與各語言的文字',
		src_lua='re1999-data，中國大陸版用戶端 {cn}：{f}', row='衣著'),
	'ja': dict(dir='ja/', sep='、', semi='；', or_='または', num='{:,}', span='{a}〜{b}', none='—',
		titles={'index': 'コスチューム', 'store': 'ショップのコスチューム', 'pass': 'ほえほえジュークボックスのコスチューム', 'events': 'イベントのコスチューム', 'sets': 'コスチューム図鑑'},
		other=['スキン'],
		routes={'store': 'ショップ', 'pass': 'ほえほえジュークボックス', 'events': 'イベント'},
		cols=dict(garment='コスチューム', arcanist='神秘学家', event='イベント', cn_price='中国本土版の価格', cn_win='中国本土版の販売期間（UTC+8）',
			gl_price='グローバル版の価格', gl_win='グローバル版の販売期間（UTC+8）', route='入手方法', cn='中国本土版クライアント', gl='グローバル版クライアント', total='合計',
			collection='シリーズ', set='セット', members='コスチューム', where='図鑑', lacks='グローバル版のセットにないコスチューム'),
		count='{s} セット、{n} 着', whole='セット全体',
		h_gallery='コスチューム図鑑', h_only='中国本土版クライアントのみ', h_outside='セット外', h_global='グローバル版クライアント',
		desc=dict(
			index=['リバース：1999 の中国本土版には初期・洞察以外のコスチューム（スキン）が {n} 着、グローバル版には {g} 着ある。',
				'リバース：1999 には初期・洞察以外のコスチューム（スキン）が {n} 着、グローバル版に {g} 着ある。'],
			store=['ショップで販売されるコスチュームは中国本土版で {n} 着、グローバル版で {g} 着。'],
			pass_=['ほえほえジュークボックスのコスチュームは中国本土版で {n} 着、グローバル版で {g} 着。'],
			events=['イベントで入手するコスチュームは中国本土版で {n} 着、グローバル版で {g} 着。'],
			sets=['コスチューム図鑑は中国本土版で {c} シリーズ {s} セット、グローバル版で {gc} シリーズ {gs} セット。']),
		cav=dict(
			index='ジュークボックスやイベントのコスチュームの多くは後にミラクルマートでも販売された。',
			sale='価格と販売期間は各クライアントが持つ最新の{shop}の販売のもので、初登場時のものではない。',
			sets='同じセットでもグローバル版クライアントは中国本土版クライアントよりコスチュームが少ないことがあり、中国本土版クライアントにしかないセットもある。'),
		applies='リバース：1999、中国本土版クライアント {cn}（バージョン {cnv}）とグローバル版クライアント {gl}（バージョン {glv}）',
		src_cn='re1999-data、中国本土版クライアント {cn}：{f}', src_gl='re1999-data-global、グローバル版クライアント {gl}：{f}と各言語のテキスト',
		src_lua='re1999-data、中国本土版クライアント {cn}：{f}', row='コスチューム'),
	'ko': dict(dir='ko/', sep=', ', semi='; ', or_=' 또는 ', num='{:,}', span='{a}~{b}', none='—',
		titles={'index': '의상', 'store': '의상 트렌드', 'pass': '유후 주크박스 의상', 'events': '이벤트 의상', 'sets': '스킨 도감'},
		other=['스킨'],
		routes={'store': '의상 트렌드', 'pass': '유후 주크박스', 'events': '이벤트'},
		cols=dict(garment='의상', arcanist='마도학자', event='이벤트', cn_price='중국 본토 가격', cn_win='중국 본토 판매 기간(UTC+8)',
			gl_price='글로벌 가격', gl_win='글로벌 판매 기간(UTC+8)', route='획득 경로', cn='중국 본토 클라이언트', gl='글로벌 클라이언트', total='합계',
			collection='시리즈', set='세트', members='의상', where='도감', lacks='글로벌 클라이언트 세트에 없는 의상'),
		count='세트 {s}개, 의상 {n}벌', whole='세트 전체',
		h_gallery='스킨 도감', h_only='중국 본토 클라이언트만', h_outside='세트 밖', h_global='글로벌 클라이언트',
		desc=dict(
			index=['리버스: 1999 중국 본토 클라이언트에는 기본·통찰 외 의상(스킨)이 {n}벌, 글로벌 클라이언트에는 {g}벌 있다.',
				'리버스: 1999에는 기본·통찰 외 의상(스킨)이 {n}벌, 글로벌에는 {g}벌 있다.'],
			store=['의상 트렌드에서 판매하는 의상은 중국 본토 클라이언트에 {n}벌, 글로벌 클라이언트에 {g}벌이다.'],
			pass_=['유후 주크박스 의상은 중국 본토 클라이언트에 {n}벌, 글로벌 클라이언트에 {g}벌이다.'],
			events=['이벤트로 얻는 의상은 중국 본토 클라이언트에 {n}벌, 글로벌 클라이언트에 {g}벌이다.'],
			sets=['스킨 도감은 중국 본토 클라이언트에 시리즈 {c}개, 세트 {s}개, 글로벌에 시리즈 {gc}개, 세트 {gs}개다.']),
		cav=dict(
			index='유후 주크박스와 이벤트 의상 다수는 나중에 미라클 백화점에서도 판매되었다.',
			sale='가격과 판매 기간은 각 클라이언트가 가진 가장 최근의 {shop} 판매이며, 의상이 처음 나왔을 때의 것이 아니다.',
			sets='같은 세트라도 글로벌 클라이언트에는 중국 본토 클라이언트보다 의상이 적을 수 있고, 중국 본토 클라이언트에만 있는 세트도 있다.'),
		applies='리버스: 1999, 중국 본토 클라이언트 {cn}({cnv} 버전)와 글로벌 클라이언트 {gl}({glv} 버전)',
		src_cn='re1999-data, 중국 본토 클라이언트 {cn}: {f}', src_gl='re1999-data-global, 글로벌 클라이언트 {gl}: {f}와 각 언어의 텍스트',
		src_lua='re1999-data, 중국 본토 클라이언트 {cn}: {f}', row='의상'),
}
# Titles of the zh-cn pages: the mainland client's words (衣着, 衣着风尚, 吼吼点唱机); the gallery's
# title is not in the mainland tables, so the global client's Simplified string (皮肤图鉴).
ZH_CN_TITLES = {'index': '衣着', 'store': '衣着风尚', 'pass': '吼吼点唱机衣着', 'events': '活动衣着', 'sets': '皮肤图鉴'}
SLUG = {'index': 'garments/index', 'store': 'garments/store', 'pass': 'garments/pass', 'events': 'garments/events', 'sets': 'garments/sets'}


def lab(lang):
	"""Labels of a language; zh-cn's are the Traditional ones converted as scripts/to-zh-cn.py converts pages."""
	if lang != 'zh-cn':
		return L[lang]

	def conv(v):
		if isinstance(v, str):
			return _CONV(v)
		if isinstance(v, dict):
			return {k: conv(x) for k, x in v.items()}
		if isinstance(v, list):
			return [conv(x) for x in v]
		return v
	out = conv(L['zh-tw']) | {'dir': 'zh-cn/', 'titles': dict(ZH_CN_TITLES), 'other': ['皮肤', '造型']}
	out['h_gallery'] = ZH_CN_TITLES['sets']
	return out


def link(path, lang):
	return f'/{lab(lang)["dir"]}{path}/'


@functools.cache
def coder(key, server):
	return {r['id']: r['lang'] for r in tab(server, 'language_coder')}.get(key, '')


def word(k, lang):
	"""A word of the game: the global client's in en, zh-tw, ja, ko; the mainland client's in zh-cn."""
	if k == 'jukebox':
		return JUKEBOX['cn'] if lang == 'zh-cn' else g.text(JUKEBOX['gl'], GLK[lang])
	if k == 'soon':  # the title of a Coming Soon slot of the gallery (HandbookSkinView)
		return coder('skinhandbook_lock_suit', 'cn') if lang == 'zh-cn' else g.text(coder('skinhandbook_lock_suit', 'gl'), GLK[lang])
	if lang == 'zh-cn':
		return ws(g.cn_row('store_entrance', ENTRANCE[k])['name'])
	return ws(g.gl_text('store_entrance', ENTRANCE[k], 'name', GLK[lang]))


def gname(i, lang):
	"""A garment's name: the global client's; the mainland client's in zh-cn and for a garment the global client lacks."""
	if lang == 'zh-cn' or i not in garments('gl'):
		return ws(garments('cn')[i]['characterSkin'])
	return ws(g.text(garments('gl')[i]['characterSkin'], GLK[lang]))


def aname(i, lang, linked=True):
	"""The arcanist of a garment, linked to its page where the page exists."""
	import scaffold
	a = arcanists()[garments('cn')[i]['characterId']]
	n = a['names']['zh-CN'] if lang == 'zh-cn' else scaffold.name(a, lang)
	if linked and (DOCS / 'arcanists' / f'{a["slug"]}.md').exists():
		return f'[{n}]({link("arcanists/" + a["slug"], lang)})'
	return n


def arcanist_key(i):
	a = arcanists()[garments('cn')[i]['characterId']]
	return (a['names']['en'].lower(), i)


def activity(i, lang):
	ga = garments('cn')[i]['gainApproach']
	if ga <= 5:
		return lab(lang)['none']
	gr = g.gl_row('activity', ga)
	if lang != 'zh-cn' and gr and gr.get('name'):
		return ws(g.text(gr['name'], GLK[lang]))
	return ws(g.cn_row('activity', ga)['name'])


def currency(cid, key, lang):
	if lang == 'zh-cn':
		return ws(g.cn_row('currency', cid)['name'])
	return ws(g.gl_text('currency', cid, 'name', GLK[lang]))


def price(cost, cost2, key, lang):
	t = lab(lang)
	parts = []
	for c in (cost, cost2):
		if c:
			_, cid, n = (int(x) for x in c.split('#'))
			parts.append(f'{currency(cid, key, lang)} {t["num"].format(n)}')
	return t['or_'].join(parts)


def iso(t):
	"""A time of store_goods (`2026-1-20 04:59:59`) with its month and day in two digits."""
	m = re.fullmatch(r'(\d{4})-(\d{1,2})-(\d{1,2}) (\d{2}:\d{2}:\d{2})', t)
	assert m, t
	return f'{m[1]}-{int(m[2]):02d}-{int(m[3]):02d} {m[4]}'


def sale_cells(i, key, lang):
	"""(price, window) of a garment in one client: every listed sale, oldest first."""
	t = lab(lang)
	rows = sales(key).get(i) if (key == 'cn' or i in garments('gl')) else None
	if not rows:
		return t['none'], t['none']
	prices = list(dict.fromkeys(price(s[2], s[3], key, lang) for s in rows))
	if len(prices) > 1:
		prices = [price(s[2], s[3], key, lang) for s in rows]
	wins = [t['span'].format(a=iso(s[0]), b=iso(s[1])) for s in rows]
	return t['semi'].join(prices), t['semi'].join(wins)


# ---------------------------------------------------------------- pages

def q(s):
	return s.replace('\\', '\\\\').replace('"', '\\"')


def fit(lang, options, **kw):
	for o in options:
		s = o.format(**kw)
		if len(s) <= LIMIT[lang]:
			return s
	raise SystemExit(f'{lang}: no description fits {LIMIT[lang]} characters: {options[-1].format(**kw)}')


def lua_url(f):
	return f'https://github.com/{g.CN["repo"]}/blob/{g.CN["commit"]}/{LUA_DIR}{f}'


def head(lang, page, desc, caveat, extra=()):
	t = lab(lang)
	titles = {lg: (lab(lg)['titles'][page] if lg != 'zh-cn' else ZH_CN_TITLES[page]) for lg in LANGS + ['zh-cn']}
	names = list(titles.values())
	if page == 'index':
		names += [x for lg in LANGS + ['zh-cn'] for x in (L['zh-tw']['other'] if lg == 'zh-tw' else ['皮肤', '造型'] if lg == 'zh-cn' else L[lg]['other'])]
	title = titles[lang]
	aliases = [x for x in dict.fromkeys(names) if x != title]
	cn, gl = g.CN['build'], g.GL['build']
	src = [(t['src_cn'].format(cn=cn, f=FILES), f'https://github.com/{g.CN["repo"]}/tree/{g.CN["commit"]}/data/json'),
		(t['src_gl'].format(gl=gl, f=FILES), f'https://github.com/{g.GL["repo"]}/tree/{g.GL["commit"]}/data/json')]
	for part in ('route',) + tuple(extra):
		for f in LUA[part]:
			src.append((t['src_lua'].format(cn=cn, f=f.rsplit('/', 1)[1]), lua_url(f)))
	fm = ['---', f'title: "{q(title)}"', f'description: "{q(desc)}"', f'appliesTo: "{t["applies"].format(cn=cn, gl=gl, cnv=g.CN["version"], glv=g.GL["version"])}"',
		f'caveat: "{q(caveat)}"', f'lastVerified: {VERIFIED}', 'aliases:'] + [f'  - "{q(x)}"' for x in aliases]
	fm += ['sources:'] + [f'  - title: "{q(s)}"\n    url: {u}' for s, u in src] + ['---', '']
	return '\n'.join(fm)


def counts(key):
	return collections.Counter(route(r) for r in garments(key).values())


def route_rows(r):
	"""The garments of a route page, in its order: by arcanist (English name), then id."""
	return sorted((i for i, row in garments('cn').items() if route(row) == r), key=arcanist_key)


def route_page(r, lang):
	t, c = lab(lang), lab(lang)['cols']
	cols = [c['garment'], c['arcanist']] + ([c['event']] if r == 'events' else []) + [c['cn_price'], c['cn_win'], c['gl_price'], c['gl_win']]
	body = ['| ' + ' | '.join(cols) + ' |', '|' + ' --- |' * len(cols)]
	for i in route_rows(r):
		cp, cw = sale_cells(i, 'cn', lang)
		gp, gw = sale_cells(i, 'gl', lang)
		cells = [gname(i, lang), aname(i, lang)] + ([activity(i, lang)] if r == 'events' else []) + [cp, cw, gp, gw]
		body.append('| ' + ' | '.join(x.replace('|', '\\|') for x in cells) + ' |')
	n, gn = counts('cn')[r], counts('gl')[r]
	desc = fit(lang, t['desc']['pass_' if r == 'pass' else r], n=n, g=gn)
	shop = {'store': word('shop', lang), 'pass': f'{word("mart", lang)}（{word("new", lang)}）' if lang in ('zh-tw', 'zh-cn', 'ja') else f'{word("mart", lang)} ({word("new", lang)})',
		'events': f'{word("mart", lang)}（{word("revisited", lang)}）' if lang in ('zh-tw', 'zh-cn', 'ja') else f'{word("mart", lang)} ({word("revisited", lang)})'}[r]
	caveat = t['cav']['sale'].format(shop=shop)
	return head(lang, r, desc, caveat, ('sale',)) + '\n'.join(body) + '\n'


def outside_rows():
	"""The garments of the mainland client in no set of its gallery, in id order."""
	sets = in_set('cn')
	return [i for i in garments('cn') if i not in sets]


def set_name(s_id, lang, kind_='low'):
	table = f'handbook_skin_{kind_}'
	gr = g.gl_row(table, s_id)
	if lang != 'zh-cn' and gr:
		return ws(g.text(gr['name'], GLK[lang]))
	return ws(g.cn_row(table, s_id)['name'])


def member(i, lang):
	return f'{gname(i, lang)} ({aname(i, lang, linked=False)})' if lang in ('en', 'ko') else f'{gname(i, lang)}（{aname(i, lang, linked=False)}）'


def sets_page(lang):
	t, c = lab(lang), lab(lang)['cols']
	col, _ = gallery('cn')
	body = [f'| {c["collection"]} | {c["set"]} | {c["members"]} |', '| --- | --- | --- |']
	for h, sets in col:
		for s, ids in sets:
			body.append(f'| {set_name(h["id"], lang, "high")} | {set_name(s["id"], lang)} | {t["sep"].join(member(i, lang) for i in ids)} |')
	soon = gallery('cn')[1]
	body += ['', f'## {t["h_outside"]}', '', f'| {c["garment"]} | {c["arcanist"]} | {c["where"]} |', '| --- | --- | --- |']
	for i in outside_rows():
		body.append(f'| {gname(i, lang)} | {aname(i, lang)} | {word("soon", lang) if i in soon else t["none"]} |')
	body += ['', f'## {t["h_global"]}', '', f'| {c["collection"]} | {c["set"]} | {c["lacks"]} |', '| --- | --- | --- |']
	gsets = {s['id']: ids for _, ss in gallery('gl')[0] for s, ids in ss}
	for h, sets in col:
		for s, ids in sets:
			if s['id'] not in gsets:
				cell = t['whole']
			else:
				lack = [i for i in ids if i not in gsets[s['id']]]
				if not lack:
					continue
				cell = t['sep'].join(member(i, lang) for i in lack)
			body.append(f'| {set_name(h["id"], lang, "high")} | {set_name(s["id"], lang)} | {cell} |')
	gcol = gallery('gl')[0]
	desc = fit(lang, t['desc']['sets'], c=len(col), s=sum(len(x) for _, x in col), gc=len(gcol), gs=sum(len(x) for _, x in gcol))
	return head(lang, 'sets', desc, t['cav']['sets'], ('gallery',)) + '\n'.join(body) + '\n'


def count_cell(sets, lang):
	t = lab(lang)
	n = sum(len(ids) for _, ids in sets)
	return t['count1'].format(n=n) if len(sets) == 1 and 'count1' in t else t['count'].format(s=len(sets), n=n)


def index_page(lang):
	t, c = lab(lang), lab(lang)['cols']
	cc, gc = counts('cn'), counts('gl')
	body = [f'| {c["route"]} | {c["cn"]} | {c["gl"]} |', '| --- | --- | --- |']
	for r in ROUTES:
		body.append(f'| [{t["routes"][r]}]({link("garments/" + r, lang)}) | {cc[r]} | {gc[r]} |')
	body.append(f'| {c["total"]} | {sum(cc.values())} | {sum(gc.values())} |')
	body += ['', f'## {t["h_gallery"]}', '', f'| {c["collection"]} | {c["cn"]} | {c["gl"]} |', '| --- | --- | --- |']
	gcol = {h['id']: sets for h, sets in gallery('gl')[0]}
	for h, sets in gallery('cn')[0]:
		cell = count_cell(sets, lang)
		gs = gcol.get(h['id'])
		gcell = count_cell(gs, lang) if gs else t['none']
		body.append(f'| [{set_name(h["id"], lang, "high")}]({link("garments/sets", lang)}) | {cell} | {gcell} |')
	body += ['', f'## {t["h_only"]}', '', f'| {c["garment"]} | {c["arcanist"]} | {c["route"]} |', '| --- | --- | --- |']
	for i in sorted(mainland_only(), key=arcanist_key):
		r = route(garments('cn')[i])
		body.append(f'| {gname(i, lang)} | {aname(i, lang)} | [{t["routes"][r]}]({link("garments/" + r, lang)}) |')
	desc = fit(lang, t['desc']['index'], n=sum(cc.values()), g=sum(gc.values()))
	return head(lang, 'index', desc, t['cav']['index'], ('gallery',)) + '\n'.join(body) + '\n'


def pages(lang):
	return {'index': index_page(lang), 'store': route_page('store', lang), 'pass': route_page('pass', lang),
		'events': route_page('events', lang), 'sets': sets_page(lang)}


def write(lang):
	d = DOCS / lab(lang)['dir'] / 'garments'
	d.mkdir(parents=True, exist_ok=True)
	for name, text in pages(lang).items():
		(d / f'{name}.md').write_text(text)
	return len(pages(lang))


# ---------------------------------------------------------------- arcanist pages

def garment_row(slug, lang):
	"""The Garments cell of an arcanist's profile table (pipeline/scaffold.py): every garment of the
	arcanist besides the default and Insight ones, in id order, each linked to the page of its route;
	a garment the global client lacks by its Simplified Chinese name. None when there is none."""
	a = next((a for a in arcanists().values() if a['slug'] == slug), None)
	ids = [i for i, r in garments('cn').items() if a and r['characterId'] == a['id']]
	if not ids:
		return None
	return lab(lang)['sep'].join(f'[{gname(i, lang)}]({link("garments/" + route(garments("cn")[i]), lang)})' for i in ids)


def zh_cn_rows():
	"""Rewrite the Garments row of the zh-cn arcanist pages (converted from zh-tw by to-zh-cn.py)
	with the mainland client's names."""
	label = lab('zh-cn')['row']
	n = 0
	for p in sorted((DOCS / 'zh-cn' / 'arcanists').glob('*.md')):
		text = p.read_text()
		cell = garment_row(p.stem, 'zh-cn')
		new = re.sub(rf'^\| {re.escape(label)} \| .* \|$', lambda _: f'| {label} | {cell} |', text, count=1, flags=re.M) if cell else text
		if new != text:
			p.write_text(new)
			n += 1
	return n


def write_zh_cn(conv):
	"""The zh-cn pages (scripts/to-zh-cn.py): labels converted from Traditional Chinese, names from the mainland client."""
	global _CONV
	_CONV = conv
	return write('zh-cn'), zh_cn_rows()


# ---------------------------------------------------------------- upstream

def facts():
	"""{page: {part: value}}: what each garment page rests on, both clients, for pipeline/upstream.py."""
	out = collections.defaultdict(dict)
	for key in ('cn', 'gl'):
		for i, r in garments(key).items():
			out[f'garments/{route(r)}'][f'{key} {i}'] = {'name': ws(r['characterSkin']) if key == 'cn' else ws(g.text(r['characterSkin'], 'en')),
				'arcanist': r['characterId'], 'gainApproach': r['gainApproach'], 'sales': sales(key).get(i, [])}
		out['garments/sets'][key] = [(h['id'], [(s['id'], ids) for s, ids in sets]) for h, sets in gallery(key)[0]]
		out['garments/sets'][f'{key} coming soon'] = sorted(gallery(key)[1])
	out['garments/index']['mainland only'] = mainland_only()
	return dict(out)


def main(argv):
	if argv[:1] == ['check']:
		errors = check()
		for e in errors:
			print(e)
		print(f'garments: {len(garments("cn"))} mainland, {len(garments("gl"))} global, {len(errors)} problem(s)')
		return 1 if errors else 0
	if argv[:1] == ['write']:
		errors = check()
		if errors:
			print('\n'.join(errors))
			return 1
		langs = argv[1:] or LANGS
		for lang in langs:
			write(lang)
		print(f'garment pages: {len(langs)} languages x 5')
		return 0
	print(__doc__)
	return 2


if __name__ == '__main__':
	sys.exit(main(sys.argv[1:]))
