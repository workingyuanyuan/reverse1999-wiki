"""The materials page and the resource stages page, written through pipeline/write_systems.py.

materials: every material of the four kinds the Wilderness crafts (formula_showtype.json: Insight,
  Wilderness, Resonance, Psychube; item subTypes 11, 19, 12, 18), with its rarity, its recipe
  (formula.json: costMaterial and the Sharpodonty of costScore; Fandom gives the same on the pages in
  FANDOM_ITEMS), rarity as the client's rare + 1 (Fandom's rarity on those pages), the stages that drop it and the
  other places the game's obtain list names (item.json sources -> jump.json).
  Stages: the rewardList of every main-story and resource stage in episode.json, `type#id#flag`, where
  flag is the label the game shows (language_coder.json dungeon_prob_flag<n>: 1 Fixed, 2 Common,
  3 Possible, 4 Rare, 9 Uncommon; DungeonRewardView.lua reads reward[3] as the flag). Stages
  labelled Possible are counted where there are more than LIST_UP_TO, the others listed. A Hard Mode stage (chapter type 2) carries the
  code of the Story Mode stage it follows (preEpisode), as Fandom files Hard as a tab of that stage.
  A stage whose first clear gives the material (bonus.json firstBonus) is listed under the game's 1st Clear
  label; a stage the obtain list names outside the scanned chapters goes to the other sources.
resource-stages: cost in Cellular Activity (episode cost `2#4#n`), the drops of rewardList with their
  labels (the displayed list, which Fandom matches for Pneuma Analysis where fixBonus differs), the fixed
  amount of bonus.json fixBonus for the two stages whose rewardList is empty (The
  Poussiere and Mintage Aesthetics, which Fandom gives the same), the free-clear drops of Pneuma
  Analysis (freeDisplayList), the first-clear reward (firstBonus), and which Insight stages serve
  which Afflatus (the Insight materials in character_rank.json consume, by career).
The two clients agree on every value read here (checked in check_clients()); the page gives one.
"""
import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gamedata as g  # noqa: E402
import scaffold as s  # noqa: E402

VERIFIED = '2026-12-09'
GLK = {'en': 'en', 'zh-tw': 'zh-TW', 'ja': 'ja', 'ko': 'ko'}
KINDS = [(301, 11), (303, 12), (304, 18), (302, 19)]  # formula showType and item subType, in page order
STORY, HARD = range(101, 108), range(201, 208)
RESOURCE = [401, 501, 601, 701, 702, 703, 704, 1001]
INSIGHT_STAGES = {'11501': 701, '11502': 702, '11503': 703, '11504': 704}  # family of an Insight book -> its stage
CAREER_ORDER = ['Mineral', 'Star', 'Plant', 'Beast', 'Spirit', 'Intellect']
FLAGS = [1, 2, 9, 4]  # listed, in this order; 3 (Possible) is counted past LIST_UP_TO stages
FIRST = 0  # a stage whose first clear gives the item (bonus.json firstBonus), listed last
RANK = [1, 2, 9, 3, 4, FIRST]  # better label first, when a stage lists an item twice
LIST_UP_TO = 8
SPLIT_OVER = 20  # a kind with more materials than this gets a table per rarity
FANDOM = {
	'The Poussiere': 'https://reverse1999.fandom.com/wiki/The_Poussiere?oldid=7621',
	'Mintage Aesthetics': 'https://reverse1999.fandom.com/wiki/Mintage_Aesthetics?oldid=7620',
	'Pneuma Analysis': 'https://reverse1999.fandom.com/wiki/Pneuma_Analysis?oldid=7727',
}
# Item pages read for rarity (the client's rare + 1, as for arcanists and Psychubes) and recipes.
FANDOM_ITEMS = {
	'Trembling Tooth': 'https://reverse1999.fandom.com/wiki/Trembling_Tooth?oldid=107491',
	'Golden Beetle': 'https://reverse1999.fandom.com/wiki/Golden_Beetle?oldid=107514',
	'Walking Terror': 'https://reverse1999.fandom.com/wiki/Walking_Terror?oldid=107532',
	'Moment of Dissonance': 'https://reverse1999.fandom.com/wiki/Moment_of_Dissonance?oldid=34295',
	'Kern Madam': 'https://reverse1999.fandom.com/wiki/Kern_Madam?oldid=34282',
}
STORY_PIN = __import__('json').loads((Path(__file__).resolve().parent.parent / 'records' / 'story.json').read_text())
CN_JSON, GL_JSON = g.CN_JSON, g.GL_JSON


def parts(spec):
	"""`type#id#a[#b]|...` -> tuples of ints."""
	return [tuple(int(x) for x in p.split('#')) for p in (spec or '').split('|') if p]


def coder(key, lang):
	return g.text({r['id']: r['lang'] for r in g.gl('language_coder')}[key], GLK[lang])


def flag(n, lang):
	return coder(f'dungeon_prob_flag{n}', lang)


def name(kind, i, lang):
	"""The global client's name of an item (1), currency (2) or Psychube (9)."""
	t = {1: 'item', 2: 'currency', 9: 'equip'}[kind]
	n = g.gl_text(t, i, 'name', GLK[lang])
	assert n, f'no {lang} name for {t} {i}'
	return n


def num(n, lang):
	return s.L[lang]['num'].format(n)


def stage_codes():
	"""Episode id -> stage code: main story from the Story Compendium (as the story pages), resource
	stages from the chapter's chapterIndex and the stage's place in the chapter."""
	import story
	chapters, _ = story.models()
	codes = {st['id']: st['code'] for c in chapters if c['index'] for st in c['stages']}
	for cid in RESOURCE:
		idx = g.gl_row('chapter', cid)['chapterIndex']
		for k, e in enumerate(chapter_stages(cid), 1):
			codes[e['id']] = f'{idx}-{k:02d}'
	return codes


def chapter_stages(cid):
	"""The stages of a chapter in play order (each follows its preEpisode)."""
	eps = [e for e in g.cn('episode') if e['chapterId'] == cid]
	by_pre = {e['preEpisode']: e for e in eps}
	ids = {e['id'] for e in eps}
	first = [e for e in eps if e['preEpisode'] not in ids]
	assert len(first) == 1, f'chapter {cid}: {len(first)} first stages'
	out = first
	while out[-1]['id'] in by_pre:
		out.append(by_pre[out[-1]['id']])
	assert len(out) == len(eps), f'chapter {cid}: the stages do not form one chain'
	return out


def check_clients():
	"""Every table field this module reads is the same in both clients (the rows the pages use)."""
	kinds = dict((b, a) for a, b in KINDS)
	eps = [e for e in g.cn('episode') if e['chapterId'] in [*STORY, *HARD, *RESOURCE]]
	bonuses = {e[k] for e in eps for k in ('bonus', 'firstBonus')}
	jumps = {int(x.split('#')[0]) for i in g.cn('item') if i['subType'] in kinds for x in i['sources'].split('|') if x}
	for table, fields, keep in [
		('episode', ('chapterId', 'cost', 'rewardList', 'firstBonus', 'bonus', 'freeDisplayList', 'preEpisode'), lambda r: r['chapterId'] in [*STORY, *HARD, *RESOURCE]),
		('item', ('subType', 'rare', 'sources'), lambda r: r['subType'] in kinds),
		('formula', ('type', 'showType', 'produce', 'costMaterial', 'costScore'), lambda r: r['type'] == 2),
		('bonus', ('fixBonus',), lambda r: r['id'] in bonuses),
		('jump', ('param',), lambda r: r['id'] in jumps),
	]:
		cn = {r['id']: tuple(r[f] for f in fields) for r in g.cn(table) if keep(r)}
		gl = {r['id']: tuple(r[f] for f in fields) for r in g.gl(table) if r['id'] in cn}
		diff = [i for i in cn if cn[i] != gl.get(i)]
		assert not diff, f'{table}: the clients differ on {diff[:5]}'


def materials_data(codes=None):
	"""Every material's row; `codes` {} names stages by episode id (pipeline/upstream.py, without the Compendium)."""
	codes = stage_codes() if codes is None else codes
	eps = {e['id']: e for e in g.cn('episode')}
	recipes = {}
	for f in g.cn('formula'):
		if f['type'] == 2:
			(_, out, n), = parts(f['produce'])
			assert n == 1
			score = parts(f['costScore'])
			assert all(k == 2 and i == 3 for k, i, _ in score), f'formula {f["id"]}: a cost other than Sharpodonty'
			recipes[out] = {'kind': f['showType'], 'in': [(i, n) for _, i, n in parts(f['costMaterial'])], 'sharp': sum(n for *_, n in score)}
	bonus = {b['id']: b for b in g.cn('bonus')}
	scanned = {i for i, e in eps.items() if e['chapterId'] in STORY or e['chapterId'] in HARD or e['chapterId'] in RESOURCE}
	drops = collections.defaultdict(dict)  # item -> stage -> flag; a stage that lists an item twice keeps the better label
	for eid in scanned:
		for p in parts(eps[eid]['rewardList']):
			if p[0] == 1:
				old = drops[p[1]].get(eid)
				drops[p[1]][eid] = p[2] if old is None else min(old, p[2], key=RANK.index)
		for p in parts(bonus[eps[eid]['firstBonus']]['fixBonus']) if eps[eid]['firstBonus'] else []:
			if p[0] == 1:
				drops[p[1]].setdefault(eid, FIRST)
	rows = []
	for show, sub in KINDS:
		for it in sorted((i for i in g.cn('item') if i['subType'] == sub), key=lambda i: (i['rare'], i['id'])):
			r = recipes.get(it['id'])
			assert not r or r['kind'] == show, f'item {it["id"]} is crafted under another kind'
			st = []
			for eid, fl in drops.get(it['id'], {}).items():
				e = eps[eid]
				hard = e['chapterId'] in HARD
				base = eps[e['preEpisode']] if hard else e
				if hard:
					assert base['chapterId'] == e['chapterId'] - 100 and base['name'] == e['name'], f'hard stage {eid}'
				assert fl in RANK, f'stage {eid}: flag {fl}'
				code = codes.get(base['id'], str(base['id']))
				st.append({'id': eid, 'code': code, 'hard': hard, 'flag': fl, 'order': (base['chapterId'] % 100, hard, code)})
			others = []
			for src in (it['sources'] or '').split('|'):
				if not src:
					continue
				j = g.cn_row('jump', int(src.split('#')[0]))
				kind, *arg = j['param'].split('#')
				# Stages scanned here, resource chapters and crafting have columns of their own.
				if kind == '4' and int(arg[0]) in scanned:
					assert int(arg[0]) in drops.get(it['id'], {}), f'item {it["id"]}: the game lists stage {arg[0]}, which neither drops nor first-clears it'
					continue
				if (kind == '3' and int(arg[0]) in RESOURCE) or (kind == '15' and r):
					continue
				others.append(j['id'])
			rows.append({'id': it['id'], 'kind': show, 'rare': it['rare'], 'recipe': r, 'stages': sorted(st, key=lambda x: x['order']), 'others': others})
	return rows


MT = {
	'en': dict(title='Materials', desc='Reverse: 1999 has {n} materials for Insight, Resonance, Psychubes and the Wilderness; {c} can be crafted.',
		caveat='A stage code marked Hard is the Hard Mode of that main-story stage, which drops other materials than its Story Mode.',
		sec='{x} materials', cols=('Material', 'Rarity', 'Crafted from', 'Stages', 'Other sources'),
		rarity='Rarity {n}', count='{f}: {n} stages', times='{n} ×{k}', colon='{f}: {v}', sep=', ', group='; ', code='{c} {h}',
		src=('re1999-data, mainland client {cn}: {f}', 're1999-data-global, global client {gl}: {f} and the names in each language'),
		story='Reverse: 1999 Story Compendium, commit {c}: the order of the main-story stages (stage codes)'),
	'zh-tw': dict(title='材料', desc='重返未來：1999 的洞悉、共鳴、心相與荒原材料共 {n} 種，其中 {c} 種可以合成。',
		caveat='關卡代號後標有厄險的，是該主線關卡的厄險模式，掉落的材料與故事模式不同。',
		sec='{x}材料', cols=('材料', '稀有度', '合成材料', '掉落關卡', '其他來源'),
		rarity='稀有度 {n}', count='{f}：{n} 個關卡', times='{n} ×{k}', colon='{f}：{v}', sep='、', group='；', code='{c} {h}',
		src=('re1999-data，中國大陸版用戶端 {cn}：{f}', 're1999-data-global，國際版用戶端 {gl}：{f}與各語言的名稱'),
		story='Reverse: 1999 Story Compendium，commit {c}：主線關卡的順序（關卡代號）'),
	'ja': dict(title='素材', desc='リバース：1999 の洞察・共鳴・心相・ウィルダネスの素材は {n} 種で、そのうち {c} 種は合成できる。',
		caveat='ステージコードにデンジャラスと付くものは、そのメインストーリーステージのデンジャラスモードで、ストーリーとは落ちる素材が違う。',
		sec='{x}素材', cols=('素材', 'レア度', '合成に使う素材', 'ドロップするステージ', 'その他の入手先'),
		rarity='レア度 {n}', count='{f}：{n} ステージ', times='{n} ×{k}', colon='{f}：{v}', sep='、', group='；', code='{c} {h}',
		src=('re1999-data、中国本土版クライアント {cn}：{f}', 're1999-data-global、グローバル版クライアント {gl}：{f}と各言語の名称'),
		story='Reverse: 1999 Story Compendium、commit {c}：メインストーリーのステージの順序（ステージコード）'),
	'ko': dict(title='재료', desc='리버스: 1999의 통찰·공명·의지·황무지 재료는 {n}종이며, 그중 {c}종은 합성할 수 있다.',
		caveat='스테이지 코드 뒤에 하드가 붙은 것은 그 메인 스토리 스테이지의 하드 모드이며, 스토리 모드와 드롭하는 재료가 다르다.',
		sec='{x} 재료', cols=('재료', '희귀도', '합성 재료', '드롭 스테이지', '기타 획득처'),
		rarity='희귀도 {n}', count='{f}: {n}개 스테이지', times='{n} ×{k}', colon='{f}: {v}', sep=', ', group='; ', code='{c} {h}',
		src=('re1999-data, 중국 본토 클라이언트 {cn}: {f}', 're1999-data-global, 글로벌 클라이언트 {gl}: {f} 및 각 언어의 이름'),
		story='Reverse: 1999 Story Compendium, commit {c}: 메인 스토리 스테이지의 순서(스테이지 코드)'),
}
MAT_ALIASES = ['Materials', '材料', '素材', '재료', 'Crafting materials', '合成材料', '合成素材', '합성 재료', 'Material drops', '材料掉落', '素材ドロップ', '재료 드롭', 'Craft in the Wilderness', '荒原合成']
MAT_FILES = 'item.json, formula.json, episode.json, bonus.json, chapter.json, jump.json, language_coder.json'


def other(j, lang, t):
	"""The obtain-list entry's name; a stage outside the scanned chapters is named with its chapter."""
	n = g.gl_text('jump', j, 'name', GLK[lang])
	kind, *arg = g.cn_row('jump', j)['param'].split('#')
	if kind == '4':
		n = t['colon'].format(f=g.gl_text('chapter', g.cn_row('episode', int(arg[0]))['chapterId'], 'name', GLK[lang]), v=n)
	return n


def materials(lang, fm):
	check_clients()
	t = MT[lang]
	rows = materials_data()
	hard = coder('dungeon_lock_tips_hard2', lang)
	body = []
	for show, _ in KINDS:
		kind = g.text(g.gl_row('formula_showtype', show)['name'], GLK[lang])
		mine = [r for r in rows if r['kind'] == show]
		body += [f'## {t["sec"].format(x=kind)}', '']
		# A long kind gets a table per rarity: one table of 58 rows is all a readability-style
		# extractor keeps of the page (scripts/check-dist.mjs).
		split = len(mine) > SPLIT_OVER
		head = ['| ' + ' | '.join(c for k, c in enumerate(t['cols']) if not (split and k == 1)) + ' |', '|' + ' --- |' * (len(t['cols']) - split)]
		if not split:
			body += head
		for k, r in enumerate(mine):
			if split and (k == 0 or mine[k - 1]['rare'] != r['rare']):
				body += ([''] if k else []) + [f'### {t["rarity"].format(n=r["rare"] + 1)}', ''] + head
			rec = '—'
			if r['recipe']:
				ins = [t['times'].format(n=name(1, i, lang), k=n) for i, n in r['recipe']['in']]
				ins.append(t['times'].format(n=name(2, 3, lang), k=num(r['recipe']['sharp'], lang)))
				rec = t['sep'].join(ins)
			groups = []
			for f in FLAGS:
				codes = [t['code'].format(c=x['code'], h=hard) if x['hard'] else x['code'] for x in r['stages'] if x['flag'] == f]
				if codes:
					groups.append(t['colon'].format(f=flag(f, lang), v=t['sep'].join(codes)))
			possible = [t['code'].format(c=x['code'], h=hard) if x['hard'] else x['code'] for x in r['stages'] if x['flag'] == 3]
			if len(possible) > LIST_UP_TO:
				groups.append(t['count'].format(f=flag(3, lang), n=len(possible)))
			elif possible:
				groups.append(t['colon'].format(f=flag(3, lang), v=t['sep'].join(possible)))
			first = [t['code'].format(c=x['code'], h=hard) if x['hard'] else x['code'] for x in r['stages'] if x['flag'] == FIRST]
			if first:
				groups.append(t['colon'].format(f=coder('material_jump_probability_normal', lang), v=t['sep'].join(first)))
			others = t['sep'].join(other(j, lang, t) for j in r['others']) or '—'
			rar = '' if split else f' {r["rare"] + 1} |'
			body.append(f'| {name(1, r["id"], lang)} |{rar} {rec} | {t["group"].join(groups) or "—"} | {others} |')
		body.append('')
	n, c = len(rows), sum(bool(r['recipe']) for r in rows)
	srcs = [(t['src'][0].format(cn=s.CN['build'], f=MAT_FILES), CN_JSON.rstrip('/')),
		(t['src'][1].format(gl=s.GL['build'], f=MAT_FILES), GL_JSON.rstrip('/'))]
	srcs.append((t['story'].format(c=STORY_PIN['commit'][:7]), f'https://github.com/{STORY_PIN["repo"]}/tree/{STORY_PIN["commit"]}'))
	srcs += [(RT[lang]['fandom'].format(p=p, r=u.rsplit('=', 1)[1]), u) for p, u in FANDOM_ITEMS.items()]
	return fm(t['title'], t['desc'].format(n=n, c=c), s.L[lang]['applies_gl'], t['caveat'], MAT_ALIASES, srcs, VERIFIED) + '\n'.join(body).rstrip('\n') + '\n'


# ---------------------------------------------------------------- resource stages

def afflatus_stages():
	"""Afflatus -> the Insight stages whose materials its arcanists take (character_rank.json consume)."""
	per = collections.defaultdict(set)
	heroes = {a['id']: a for a in s.REC.values()}
	for r in g.cn('character_rank'):
		a = heroes.get(r['heroId'])
		if not a:
			continue
		fam = {str(i)[:5] for k, i, _ in parts(r.get('consume')) if k == 1 and str(i)[:5] in INSIGHT_STAGES}
		if fam:
			per[a['id']] |= fam
	out = collections.defaultdict(set)
	for hid, fam in per.items():
		out[heroes[hid]['afflatus']].add(frozenset(fam))
	assert all(len(v) == 1 for v in out.values()), f'arcanists of one Afflatus take different stages: {dict(out)}'
	return {k: sorted(INSIGHT_STAGES[f] for f in next(iter(v))) for k, v in out.items()}


def resource_data():
	bonus = {b['id']: b for b in g.cn('bonus')}
	out = {}
	for cid in RESOURCE:
		rows = []
		for e in chapter_stages(cid):
			(k, i, cost), = parts(e['cost'])
			assert (k, i) == (2, 4), f'stage {e["id"]} costs something other than Cellular Activity'
			drops = parts(e['rewardList'])
			fixed = parts(bonus[e['bonus']]['fixBonus']) if not drops else []
			first = parts(bonus[e['firstBonus']]['fixBonus'])
			rows.append({'id': e['id'], 'cost': cost, 'drops': drops, 'fixed': fixed, 'free': parts(e['freeDisplayList']), 'first': first})
		out[cid] = rows
	return out


RT = {
	'en': dict(title='Resource stages', desc='Reverse: 1999 has {k} kinds of resource stage, each of {lo} to {hi} stages that cost {c0} to {c1} Cellular Activity.',
		caveat='{spa} arcanists take the Insight materials of {sp}, {ita} arcanists those of {it}.',
		aff='Insight stages by Afflatus', affcols=('Afflatus', 'Insight stages'),
		cols=('Stage', 'Cellular Activity', 'Drops'), free='Special drops',
		freeline='The first two clears of each day cost no Cellular Activity and give the special drops.[^1]',
		firsth='First clear', first='The first clear of every stage gives {base}; of a {pa} stage, also {extra}.',
		times='{n} ×{k}', colon='{f}: {v}', sep=', ', group='; ', and_=' and ',
		fandom='Reverse: 1999 Wiki (Fandom), {p}, revision {r}',
		src=('re1999-data, mainland client {cn}: {f}', 're1999-data-global, global client {gl}: {f} and the names in each language')),
	'zh-tw': dict(title='資源關卡', desc='重返未來：1999 的資源關卡有 {k} 種，每種 {lo} 到 {hi} 關，消耗 {c0} 到 {c1} 細胞活性。',
		caveat='{spa}系神秘學家使用{sp}的洞悉材料，{ita}系神秘學家使用{it}的洞悉材料。',
		aff='各靈感對應的洞悉關卡', affcols=('靈感', '洞悉關卡'),
		cols=('關卡', '細胞活性', '掉落'), free='特殊掉落',
		freeline='每天前兩次通關不消耗細胞活性，並給予特殊掉落。[^1]',
		firsth='首次通關', first='每一關首次通關給予{base}；{pa}的關卡另給{extra}。',
		times='{n} ×{k}', colon='{f}：{v}', sep='、', group='；', and_='與',
		fandom='Reverse: 1999 Wiki (Fandom)：{p}，修訂版本 {r}',
		src=('re1999-data，中國大陸版用戶端 {cn}：{f}', 're1999-data-global，國際版用戶端 {gl}：{f}與各語言的名稱')),
	'ja': dict(title='資源ステージ', desc='リバース：1999 の資源ステージは {k} 種類あり、それぞれ {lo}〜{hi} ステージで、細胞活性を {c0}〜{c1} 消費する。',
		caveat='{spa}の神秘学家は{sp}の洞察素材を、{ita}の神秘学家は{it}の洞察素材を使う。',
		aff='霊感ごとの洞察ステージ', affcols=('霊感', '洞察ステージ'),
		cols=('ステージ', '細胞活性', 'ドロップ'), free='特別ドロップ',
		freeline='毎日最初の 2 回のクリアは細胞活性を消費せず、特別ドロップが得られる。[^1]',
		firsth='初回クリア', first='どのステージも初回クリアで{base}が得られる。{pa}のステージではさらに{extra}。',
		times='{n} ×{k}', colon='{f}：{v}', sep='、', group='；', and_='と',
		fandom='Reverse: 1999 Wiki (Fandom)：{p}、版 {r}',
		src=('re1999-data、中国本土版クライアント {cn}：{f}', 're1999-data-global、グローバル版クライアント {gl}：{f}と各言語の名称')),
	'ko': dict(title='자원 스테이지', desc='리버스: 1999의 자원 스테이지는 {k}종류이며, 종류마다 {lo}~{hi}개 스테이지가 세포 활성을 {c0}~{c1} 소모한다.',
		caveat='{spa} 마도학자는 {sp}의 통찰 재료를, {ita} 마도학자는 {it}의 통찰 재료를 쓴다.',
		aff='영감별 통찰 스테이지', affcols=('영감', '통찰 스테이지'),
		cols=('스테이지', '세포 활성', '드롭'), free='특별 드롭',
		freeline='매일 처음 두 번의 클리어는 세포 활성을 소모하지 않고 특별 드롭을 준다.[^1]',
		firsth='첫 클리어', first='모든 스테이지의 첫 클리어 보상은 {base}이다. {pa} 스테이지는 {extra}도 준다.',
		times='{n} ×{k}', colon='{f}: {v}', sep=', ', group='; ', and_=' 및 ',
		fandom='Reverse: 1999 Wiki (Fandom): {p}, 판 {r}',
		src=('re1999-data, 중국 본토 클라이언트 {cn}: {f}', 're1999-data-global, 글로벌 클라이언트 {gl}: {f} 및 각 언어의 이름')),
}
RES_ALIASES = ['Resource stages', '資源關卡', '资源关卡', '資源ステージ', '자원 스테이지', 'Insight stages', '洞悉關卡', '洞悉关卡', 'Dust farming', 'Sharpodonty farming', '刷微塵', '刷微尘']
RES_FILES = 'episode.json, chapter.json, bonus.json, character_rank.json, language_coder.json'


def resource_stages(lang, fm):
	check_clients()
	t, l = RT[lang], s.L[lang]
	data, codes = resource_data(), stage_codes()
	chap = lambda cid: g.gl_text('chapter', cid, 'name', GLK[lang])  # noqa: E731
	stage = lambda e: f'{codes[e]} {g.gl_text("episode", e, "name", GLK[lang])}'  # noqa: E731

	def item(p, with_n):
		k, i = p[0], p[1]
		n = name(k, i, lang)
		return t['times'].format(n=n, k=num(p[-1], lang)) if with_n else n

	def labelled(ps):
		"""rewardList parts: `type#id#flag` or, with a count, `type#id#flag#n`."""
		groups = collections.OrderedDict()
		for p in ps:
			groups.setdefault(p[2], []).append(item(p, len(p) == 4))
		return t['group'].join(t['colon'].format(f=flag(f, lang), v=t['sep'].join(v)) for f, v in groups.items())

	import enemies
	bosses = collections.defaultdict(list)  # stage -> boss pages, in wave order (pipeline/enemies.py)
	for a in enemies.appearances():
		b = enemies.boss_of(a['monster']) if a['boss'] else None
		if a['place'][0] == 'resource' and b and b not in bosses[a['episode']]:
			bosses[a['episode']].append(b)
	boss_cell = lambda e: t['sep'].join(enemies.boss_link(b, lang) for b in bosses[e]) or '—'  # noqa: E731
	aff = afflatus_stages()
	body = [f'## {t["aff"]}', '', f'| {t["affcols"][0]} | {t["affcols"][1]} |', '| --- | --- |']
	for a in CAREER_ORDER + [k for k in aff if k not in CAREER_ORDER]:
		body.append(f'| {l["afflatus"][a]} | {t["sep"].join(chap(c) for c in aff[a])} |')
	body.append('')
	for cid in RESOURCE:
		rows = data[cid]
		free = any(r['free'] for r in rows)
		cols = list(t['cols']) + [enemies.word('boss', lang)] + ([t['free']] if free else [])
		body += [f'## {chap(cid)}', '', '| ' + ' | '.join(cols) + ' |', '|' + ' --- |' * len(cols)]
		for r in rows:
			drops = labelled(r['drops']) if r['drops'] else t['sep'].join(item(p, True) for p in r['fixed'])
			cells = [stage(r['id']), str(r['cost']), drops, boss_cell(r['id'])] + ([labelled(r['free'])] if free else [])
			body.append('| ' + ' | '.join(cells) + ' |')
		if free:
			body += ['', t['freeline']]
		body.append('')
	firsts = {tuple(r['first']) for cid in RESOURCE if cid != 601 for r in data[cid]}
	pa = {tuple(r['first']) for r in data[601]}
	assert len(firsts) == 1 and len(pa) == 1, 'first-clear rewards differ within a group'
	base, = firsts
	extra = [p for p in next(iter(pa)) if p not in base]
	assert all(p in next(iter(pa)) for p in base)
	body += [f'## {t["firsth"]}', '', t['first'].format(base=t['sep'].join(item(p, True) for p in base), pa=chap(601),
		extra=t['sep'].join(item(p, True) for p in extra))]
	counts = [len(data[c]) for c in RESOURCE]
	costs = [r['cost'] for c in RESOURCE for r in data[c]]
	sp, it = (t['and_'].join(chap(c) for c in aff[a]) for a in ('Spirit', 'Intellect'))
	pn = g.gl_text('chapter', 601, 'name', 'en')
	files = RES_FILES + ', battle.json, monster_group.json, monster.json, monster_skill_template.json'
	srcs = [(t['src'][0].format(cn=s.CN['build'], f=files), CN_JSON.rstrip('/')),
		(t['src'][1].format(gl=s.GL['build'], f=files), GL_JSON.rstrip('/'))]
	srcs += [(t['fandom'].format(p=p, r=u.rsplit('=', 1)[1]), u) for p, u in FANDOM.items()]
	note = f'[^1]: [{t["fandom"].format(p=pn, r=FANDOM[pn].rsplit("=", 1)[1])}]({FANDOM[pn]})'
	desc = t['desc'].format(k=len(RESOURCE), lo=min(counts), hi=max(counts), c0=min(costs), c1=max(costs))
	return fm(t['title'], desc, l['applies_gl'], t['caveat'].format(sp=sp, it=it, spa=l['afflatus']['Spirit'], ita=l['afflatus']['Intellect']), RES_ALIASES, srcs, VERIFIED) + '\n'.join(body) + '\n\n' + note + '\n'
