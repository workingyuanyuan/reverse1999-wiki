"""Enemy pages: the bosses of the main story, the resource stages and the endgame modes, and the enemies of each stage.

  python3 -I pipeline/enemies.py write [lang ...]   the pages in en, zh-tw, ja, ko (default all four)
  python3 -I pipeline/enemies.py check              the HP assertion and the client comparison only

Writes src/content/docs/{,zh-tw/,ja/,ko/}enemies/: one index of bosses per kind of stage
(bosses-story, bosses-resource), one page per boss (bosses/<slug>), one page per main-story chapter
(<code>, the enemies of each stage) and one for the resource stages (resource-stages); for the
endgame modes (enemy_modes.py) a boss index and a line-up page for Mane's Bulletin (bosses-manes,
manes-bulletin) and Isle of Echoes (bosses-isle, isle-of-echoes), one page of issues each for Limbo and
Lucidscape, and four indexes of the bosses met only there (WW_INDEX). A boss met in a mode joins its story page; every other boss the global client names
gets a page of its own, those met only in Limbo or Lucidscape included. zh-cn:
scripts/to-zh-cn.py calls write_zh_cn(), which writes the same pages with the mainland client's
names and text and the Traditional labels converted. Overwrites the pages; they are not edited by hand.

The data, as the client reads it (re1999-data at the pinned commits):
  episode.battleId -> battle.monsterGroupIds (`#`, one group per wave, in order) -> monster_group:
  `monster` and `spMonster` (`#`, repeats = count) are the enemies the Enemy info screen lists for
  the wave (EnemyInfoView.lua); `bossId` (`#`) the wave's bosses, some of which that screen does not
  list (FightHelper.isBossId). episode.firstBattleId, where it differs from battleId and gives
  another line-up, is the fight of the first clear.
  A monster row is read through its skill template as FightConfig._rebuildMonsterSkin does: a field
  of monster.json wins where it has one (career only when above 0), else the template's. The name is
  highPriorityName where any highPriority field is set (FightConfig.getMonsterName), else the
  template's name; the description likewise. Afflatus is career (1 Mineral, 2 Star, 3 Plant, 4 Beast,
  5 Spirit, 6 Intellect; 8, New Born Pneuma, has no known display and is shown as a dash); damage
  is dmgType (1 Reality, 2 Mental).
  Level as the game shows it: HeroConfig.getLevelDisplayVariant with const 49 (30#70#120#180) and
  the game's own strings rank_level_display1-4 of language_coder.json in each language.
  HP: CharacterDataConfig.getMonsterHp ported in hp() (the easy-mode branch left out); a boss with
  more than one HP bar shows that value on each bar (FightConfig.getMultiHpListByMonsterId).
  Checked against the Reverse: 1999 Wiki on Fandom for the monsters in FANDOM_HP.
  Skills as EnemyInfoView shows them: passives = the template's passiveSkill cut to the monster's
  passiveSkillCount, then passiveSkillsEx, minus uiFilterSkill (FightConfig.getPassiveSkills,
  getPassiveSkillsAfterUIFilter); each incantation of activeSkill `n#rank1#rank2|...`; the Ultimate
  of each `|` part of uniqueSkill at the monster's uniqueSkillLevel (or fight_monster_unique_index).
  Name and text from skill.json and skill_effect.json; a skill with no text is left out; {name} is
  the enemy's name.
A boss page is one name of the global client: monsters of several templates under one name are
variants on that page. Parts named <stem> α to θ (Converged Mind) share one page titled by the stem.
check_clients() compares every field read here between the two clients for the stages both have.

Data layer for later modes: a boss is a list of appearances (place, stage, mode, level, HP,
monster ids); appearances() is the only reader of the stage tables.
"""
import collections
import functools
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gamedata as g  # noqa: E402
import enemy_modes as em  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / 'src' / 'content' / 'docs'
VERIFIED = '2026-12-09'
LANGS = ['en', 'zh-tw', 'ja', 'ko']
GLK = {'en': 'en', 'zh-tw': 'zh-TW', 'ja': 'ja', 'ko': 'ko'}
STORY = list(range(101, 114))  # 1ST to 13TH; 5SP (310) has no battle
HARD = list(range(201, 214))
MAINLAND = [114, 214]  # 14TH: in the mainland client only
RESOURCE = [401, 501, 601, 701, 702, 703, 704, 1001]
AFFLATUS = {1: 'Mineral', 2: 'Star', 3: 'Plant', 4: 'Beast', 5: 'Spirit', 6: 'Intellect'}
DAMAGE = {1: 'Reality', 2: 'Mental'}
RANK_LEVELS = 49  # const.json: the level caps of each Insight (ConstEnum.RankMaxLevel)
# HP of these monsters on the enemy pages of the Reverse: 1999 Wiki (Fandom), read 2026-12-09.
FANDOM_HP = {4260004: 42989, 4260204: 48195, 10111001: 60878, 30111001: 67680, 104331101: 58725,
	20100301: 26699, 30100301: 31176, 10100301: 7929, 20111001: 28226, 141007: 7937, 241007: 11800,
	340501: 6451, 61110203: 13327,
	# Mane's Bulletin (wikitext HP field) and Isle of Echoes (the variant of that id on the rendered page)
	109320101: 100000000, 109320121: 100000000, 103370111: 100000000, 901005011: 202297, 90500901: 197910, 90501001: 302292,
	90200501: 125874}
FANDOM_PAGES = {
	'Aleph, Ghost of Transcendentality': 'https://reverse1999.fandom.com/wiki/Aleph,_Ghost_of_Transcendentality_(Enemy)?oldid=108046',
	'Shadow of War': 'https://reverse1999.fandom.com/wiki/Shadow_of_War_(Enemy)?oldid=108073',
	'Krutov': 'https://reverse1999.fandom.com/wiki/Krutov_(Enemy)?oldid=108087',
	'Magnus': 'https://reverse1999.fandom.com/wiki/Magnus_(Enemy)?oldid=108053',
	'Lordbuncle': 'https://reverse1999.fandom.com/wiki/Lordbuncle_(Enemy)?oldid=107853',
	'Distortion of Faith': 'https://reverse1999.fandom.com/wiki/Distortion_of_Faith_(Enemy)?oldid=86895',
	'Captive of Transcendentality': 'https://reverse1999.fandom.com/wiki/Captive_of_Transcendentality_(Enemy)?oldid=87123',
	'Glory Days Manifest': 'https://reverse1999.fandom.com/wiki/Glory_Days_Manifest_(Enemy)?oldid=86803',
	'Facao': 'https://reverse1999.fandom.com/wiki/Facao_(Enemy)?oldid=19016',
	'Legers the Dead': 'https://reverse1999.fandom.com/wiki/Legers_the_Dead_(Enemy)?oldid=109489',
	'Ravana Statue': 'https://reverse1999.fandom.com/wiki/Ravana_Statue_(Enemy)?oldid=109680',
}
PART = re.compile(r'^(.*?)\s*[·・]?\s*([αβγδεζηθ])$')


def ints(spec):
	"""`a#b|c` -> [a, b, c]."""
	return [int(x) for x in re.split(r'[#|]', spec or '') if x.strip()]


def _split(spec):
	"""The client's split of a passive list: `#` where the string has one, else `|`."""
	sep = '#' if '#' in (spec or '') else '|'
	return [int(x) for x in (spec or '').split(sep) if x.strip()]


class Client:
	"""One client's enemy tables, indexed."""

	def __init__(self, key):
		f = g.cn if key == 'cn' else g.gl
		self.key = key
		idx = lambda rows, k='id': {r[k]: r for r in rows}  # noqa: E731
		self.episode = idx(f('episode'))
		self.battle = idx(f('battle'))
		self.group = idx(f('monster_group'))
		self.monster = idx(f('monster'))
		self.template = idx(f('monster_skill_template'))
		self.mtemplate = idx(f('monster_template'), 'template')
		self.instance = idx(f('monster_instance'))
		self.sub = idx(f('monster_sub'))
		self.level = idx(f('monster_level'))
		self.job = idx(f('monster_job'))
		self.unique = idx(f('fight_monster_unique_index'))
		self.skill = idx(f('skill'))
		self.effect = idx(f('skill_effect'))
		self.caps = ints(next(r for r in f('const') if r['id'] == RANK_LEVELS)['value'])

	def field(self, mid, name):
		"""A field as the client reads it: the monster's own, else its skill template's."""
		m = self.monster[mid]
		if name in m and (name != 'career' or m[name] > 0):
			return m[name]
		return self.template[m['skillTemplate']][name]

	def new_config(self, mid):
		m = self.monster[mid]
		return bool(m['highPriorityName'] or m['highPriorityNameEng'] or m['highPriorityDes'])

	def name(self, mid):
		"""The name as the client stores it: Simplified Chinese (cn) or a language key (gl)."""
		return self.monster[mid]['highPriorityName'] if self.new_config(mid) else self.field(mid, 'name')

	def des(self, mid):
		return self.monster[mid]['highPriorityDes'] if self.new_config(mid) else self.field(mid, 'des')

	def hp(self, mid):
		"""(HP, bars): CharacterDataConfig.getMonsterHp and the number of HP bars."""
		m = self.monster[mid]
		t = self.template[m['skillTemplate']]
		if t['instance'] > 0:
			inst = self.instance.get(t['instance'])
			sub = inst and self.sub.get(inst['sub'])
			lv = inst and self.level.get(m['level_true'] if m['level_true'] > 0 else inst['level'])
			job = sub and self.job.get(sub['job'])
			if inst and sub and lv and job:
				life = sub['life'] / 10000 * (job['life_base'] * lv['base'] + job['life_equip_base'] * lv['equip_base']) / 10000 * inst['life'] / 10000
				life = math.floor(life)
				if inst['multiHp'] > 1:
					return life / inst['multiHp'], inst['multiHp']
				return life, 1
		mt = self.mtemplate.get(m['template'])
		if not mt:
			return 0, 1
		bars = len(mt['multiHp'].split('#')) if mt['multiHp'] else 1
		return mt['life'] + m['level'] * mt['lifeGrow'], bars

	def show_level(self, level):
		"""(level within the Insight stage, Insight 0-3) as HeroConfig.getShowLevel; None for level 0 (???)."""
		if level == 0:
			return None
		for i in range(len(self.caps) - 1, -1, -1):
			if self.caps[i] < level:
				return level - self.caps[i], i + 1
		return level, 0

	def passives(self, mid):
		m = self.monster[mid]
		out = _split(self.field(mid, 'passiveSkill'))[:m['passiveSkillCount']]
		out += _split(m['passiveSkillsEx'])
		hide = set(ints(m['uiFilterSkill']))
		return [p for p in out if p not in hide]

	def actives(self, mid):
		"""Each incantation as the list of its ranks' skill ids."""
		return [ints(p)[1:] for p in (self.field(mid, 'activeSkill') or '').split('|') if p.strip()]

	def ultimates(self, mid):
		m = self.monster[mid]
		k = self.unique[mid]['index'] if mid in self.unique else m['uniqueSkillLevel']
		out = []
		for part in (self.field(mid, 'uniqueSkill') or '').split('|'):
			ids = ints(part)
			if ids:
				out.append(ids[k - 1] if k <= len(ids) else ids[-1])
		return out

	def skill_effect(self, sid):
		s = self.skill.get(sid)
		return s and self.effect.get(s['skillEffect'])


@functools.cache
def client(key):
	return Client(key)


# ---------------------------------------------------------------- appearances

def chapter_battles(cid):
	"""The battle stages of a chapter in play order: [(episode, battle id, first clear?)]. Main-story
	stages are in the order of their codes (the Story Compendium, as the story pages), a Hard Mode
	stage in that of the stage it follows, resource stages in the chain of preEpisode."""
	c = client('cn')
	if cid in RESOURCE:
		import materials
		order = materials.chapter_stages(cid)
	else:
		codes = stage_codes()
		eps = [e for e in c.episode.values() if e['chapterId'] == cid]
		key = lambda e: codes.get(e['preEpisode'] if cid > 200 else e['id'], str(e['id']))  # noqa: E731
		order = sorted(eps, key=lambda e: (len(key(e)), key(e), e['id']))
	out = []
	for e in order:
		if e['battleId']:
			out.append((e, e['battleId'], False))
		if e['firstBattleId'] and e['firstBattleId'] != e['battleId'] and lineup(e['firstBattleId']) != lineup(e['battleId']):
			out.append((e, e['firstBattleId'], True))
	return out


@functools.cache
def stage_codes():
	"""Episode id -> stage code (pipeline/materials.py: the Story Compendium for the main story)."""
	import materials
	return materials.stage_codes()


def lineup(bid, key='cn'):
	"""The waves of a battle: [{'shown': [monster ids], 'boss': [monster ids]}]."""
	c = client(key)
	out = []
	for gid in ints(c.battle[bid]['monsterGroupIds']):
		gr = c.group[gid]
		out.append({'shown': ints(gr['monster']) + ints(gr['spMonster']), 'boss': ints(gr['bossId'])})
	return out


def place_of(cid):
	if cid in RESOURCE:
		return ('resource', cid)
	return ('story', cid % 100 + 100)


def appearances():
	"""Every enemy in every battle of the stages in scope: one dict per monster per wave."""
	c = client('cn')
	out = []
	for cid in STORY + HARD + MAINLAND + RESOURCE:
		for e, bid, first in chapter_battles(cid):
			hard = cid in HARD or cid == 214
			base = c.episode[e['preEpisode']] if hard else e
			if hard:
				assert base['chapterId'] == cid - 100 and base['name'] == e['name'], f'hard stage {e["id"]}'
			for w, wave in enumerate(lineup(bid), 1):
				count = collections.Counter(wave['shown'])
				for mid in list(dict.fromkeys(wave['shown'])) + [b for b in wave['boss'] if b not in count]:
					out.append({'place': place_of(cid), 'chapter': cid, 'episode': e['id'], 'base': base['id'], 'hard': hard,
						'first': first, 'battle': bid, 'wave': w, 'monster': mid, 'count': count.get(mid, 0),
						'boss': mid in wave['boss']})
	for st in em.stages():
		for w, wave in enumerate(lineup(st['battle']), 1):
			count = collections.Counter(wave['shown'])
			for mid in list(dict.fromkeys(wave['shown'])) + [b for b in wave['boss'] if b not in count]:
				out.append({'place': (st['mode'], st['key']), 'chapter': st['mode'], 'episode': st['key'], 'base': st['key'], 'hard': False,
					'first': False, 'battle': st['battle'], 'wave': w, 'monster': mid, 'count': count.get(mid, 0),
					'boss': mid in wave['boss'], 'stage': st})
	return out


def is_mode(a):
	"""Whether an appearance is in an endgame mode (enemy_modes.py)."""
	return isinstance(a['chapter'], str)


def name_key(mid):
	"""The key that names a boss page: the global client's language key; for a monster the global client
	lacks, the key of the global monsters with the same mainland name where there is exactly one, else
	the mainland name."""
	gl = client('gl')
	if mid in gl.monster:
		return gl.name(mid)
	name = client('cn').name(mid)
	keys = _keys_by_cn_name().get(name, set())
	return next(iter(keys)) if len(keys) == 1 else name


@functools.cache
def _keys_by_cn_name():
	cn, gl = client('cn'), client('gl')
	out = collections.defaultdict(set)
	for mid in gl.monster:
		if mid in cn.monster:
			out[cn.name(mid)].add(gl.name(mid))
	return out


def text(key, lang):
	"""A global-client string; mainland strings pass through as they are."""
	if not key.startswith('language_'):
		return key
	return g.text(key, GLK.get(lang, lang))


@functools.cache
def bosses():
	"""Boss pages: {slug: {'keys': [name keys, in order], 'stem': {lang: name} or None, 'apps': [...]}}.
	A name the global client lacks (14TH) is kept with 'global': False and gets no page."""
	apps = appearances()
	by_key = collections.OrderedDict()
	for a in apps:
		if a['boss']:
			by_key.setdefault(name_key(a['monster']), []).append(a)
	pages = collections.OrderedDict()
	for key, rows in by_key.items():
		if not key.startswith('language_'):
			pages[key] = {'keys': [key], 'stem': None, 'apps': rows, 'global': False}
			continue
		en = text(key, 'en')
		m = PART.match(en)
		if m:
			stem = {lang: PART.match(text(key, lang)).group(1).strip(' ·・') for lang in ('en', 'zh-tw', 'ja', 'ko')}
			stem['zh-cn'] = PART.match(client('cn').name(rows[0]['monster'])).group(1).strip(' ·・')
			slug = slugify(stem['en'])
			p = pages.setdefault(slug, {'keys': [], 'stem': stem, 'apps': [], 'global': True})
			p['keys'].append(key)
			p['apps'] += rows
		else:
			pages[slugify(en)] = {'keys': [key], 'stem': None, 'apps': rows, 'global': True}
	# Parts appear together: every stage that has one part has all of them.
	for slug, p in pages.items():
		if p['stem']:
			waves = collections.defaultdict(set)
			for a in p['apps']:
				waves[(a['battle'], a['wave'])].add(name_key(a['monster']))
			for w, ks in waves.items():
				if ks != set(p['keys']):
					raise SystemExit(f'{slug}: battle {w[0]} wave {w[1]} has the parts {sorted(ks)}, not all of {p["keys"]}')
	# A boss gets a page where the global client names it.
	for p in pages.values():
		p['page'] = p['global']
	return pages


def slugify(s):
	s = s.lower().replace("'", '').replace('’', '')
	return re.sub(r'[^a-z0-9]+', '-', s).strip('-')


def boss_of(mid):
	"""Slug of the boss page that a monster's name belongs to, if any."""
	key = name_key(mid)
	for slug, p in bosses().items():
		if key in p['keys'] and p['page']:
			return slug
	return None


# ---------------------------------------------------------------- checks

def check_hp():
	for key in ('cn', 'gl'):
		c = client(key)
		for mid, want in FANDOM_HP.items():
			got, _ = c.hp(mid)
			assert got == want, f'{key} monster {mid}: HP {got}, Fandom {want}'


def check_clients():
	"""Every field read here, compared between the two clients for the stages that the global client
	has. Returns the differences as [(what, id, field, mainland, global)]."""
	cn, gl = client('cn'), client('gl')
	diffs = []
	eps = [e for e in cn.episode.values() if e['chapterId'] in STORY + HARD + RESOURCE]
	battles, groups, mons = set(), set(), set()
	for e in eps:
		ge = gl.episode.get(e['id'])
		for f in ('chapterId', 'preEpisode', 'battleId', 'firstBattleId'):
			if not ge or e[f] != ge[f]:
				diffs.append(('episode', e['id'], f, e[f], ge and ge[f]))
		battles |= {b for b in (e['battleId'], e['firstBattleId']) if b}
	# The endgame modes: their own tables (enemy_modes.check_clients), then their battles as above.
	diffs += em.check_clients()
	for b in em.global_battles():
		if b not in gl.battle:
			diffs.append(('battle', b, 'row', b, None))
		else:
			battles.add(b)
	for b in battles:
		if cn.battle[b]['monsterGroupIds'] != (gl.battle.get(b) or {}).get('monsterGroupIds'):
			diffs.append(('battle', b, 'monsterGroupIds', cn.battle[b]['monsterGroupIds'], (gl.battle.get(b) or {}).get('monsterGroupIds')))
		groups |= set(ints(cn.battle[b]['monsterGroupIds']))
	for gid in groups:
		for f in ('monster', 'spMonster', 'bossId'):
			if cn.group[gid][f] != (gl.group.get(gid) or {}).get(f):
				diffs.append(('monster_group', gid, f, cn.group[gid][f], (gl.group.get(gid) or {}).get(f)))
		mons |= set(ints(cn.group[gid]['monster'] + '#' + cn.group[gid]['spMonster'] + '#' + cn.group[gid]['bossId']))
	skills = set()
	for mid in mons:
		if mid not in gl.monster:
			diffs.append(('monster', mid, 'row', mid, None))
			continue
		for f in ('template', 'skillTemplate', 'level', 'level_true', 'passiveSkillCount', 'passiveSkillsEx', 'uiFilterSkill', 'uniqueSkillLevel'):
			if cn.monster[mid][f] != gl.monster[mid][f]:
				diffs.append(('monster', mid, f, cn.monster[mid][f], gl.monster[mid][f]))
		if cn.new_config(mid) != gl.new_config(mid):
			diffs.append(('monster', mid, 'highPriorityName', cn.new_config(mid), gl.new_config(mid)))
		for f, read in (('career', lambda c: c.field(mid, 'career')), ('dmgType', lambda c: c.field(mid, 'dmgType')),
				('hp', lambda c: c.hp(mid)), ('passives', lambda c: c.passives(mid)), ('actives', lambda c: c.actives(mid)),
				('ultimates', lambda c: c.ultimates(mid))):
			if read(cn) != read(gl):
				diffs.append(('monster', mid, f, read(cn), read(gl)))
		skills |= set(cn.passives(mid) + [s for r in cn.actives(mid) for s in r] + cn.ultimates(mid))
	for sid in skills:
		a, b = cn.skill_effect(sid), gl.skill_effect(sid)
		# Another effect row with the same text (skill 30460122 of a Limbo enemy) is not a difference.
		if bool(a) != bool(b) or (a and a['id'] != b['id'] and g.clean(a['desc']) != g.text(b['desc'], 'zh-CN')):
			diffs.append(('skill', sid, 'skillEffect', a and a['id'], b and b['id']))
		elif a and numbers(g.clean(a['desc'])) != numbers(g.text(b['desc'], 'zh-CN')):
			# The mainland text against the global client's own Simplified Chinese text: their numbers.
			diffs.append(('skill', sid, 'numbers', a['desc'], g.text(b['desc'], 'zh-CN')))
	return diffs


@functools.cache
def client_notes():
	"""The differences between the clients that the pages state: {'career': {monster: global career},
	'order': {monster group: global list}}; and the differences left, which stop the write."""
	notes, left = {'career': {}, 'order': {}}, []
	for d in check_clients():
		what, id_, f, a, b = d
		if what == 'monster' and f == 'career':
			notes['career'][id_] = b
		elif what == 'monster_group' and f == 'monster' and b and sorted(ints(a)) == sorted(ints(b)):
			notes['order'][id_] = ints(b)
		else:
			left.append(d)
	return notes, left


def aff_cell(mid, lang):
	"""The Afflatus of a monster, and the global client's where it differs."""
	t = lab(lang)
	out = afflatus(client('cn').field(mid, 'career'), lang)
	other = client_notes()[0]['career'].get(mid)
	return out + t['paren'].format(x=t['gl_aff'].format(a=afflatus(other, lang))) if other else out


def order_notes(battle, lang):
	"""Lines on the waves whose enemies the global client lists in another order."""
	t = lab(lang)
	out = []
	for w, gid in enumerate(ints(client('cn').battle[battle]['monsterGroupIds']), 1):
		gl_list = client_notes()[0]['order'].get(gid)
		if gl_list:
			out += [t['difforder'].format(w=w, x=t['sep'].join(dict.fromkeys(mname(m, lang) for m in gl_list))), '']
	return out


def numbers(s):
	return sorted(re.findall(r'\d+(?:\.\d+)?', (s or '').replace(',', '')))


# ---------------------------------------------------------------- page text

KEYS = {  # the game's own words, as language keys of the global client
	'boss': 'language_10125235', 'enemy': 'language_10030275', 'info': 'language_10030213', 'passive': 'language_10041596',
	'story': 'language_10022475', 'hard': 'language_10005054', 'first': 'language_10029506', 'incantation': 'language_10030082',
	'ultimate': 'language_10030457',
}
CODER = ['rank_level_display1', 'rank_level_display2', 'rank_level_display3', 'rank_level_display4']


@functools.cache
def coder(key):
	return {r['id']: r['lang'] for r in g.gl('language_coder')}[key]


def word(k, lang, conv=None):
	"""A word of the game in a language; zh-cn takes the global client's Simplified Chinese string."""
	if lang == 'zh-cn':
		return g.text(KEYS[k], 'zh-CN')
	return g.text(KEYS[k], GLK[lang])


def level_text(level, lang):
	"""The level as the Enemy info screen shows it (HeroConfig.getLevelDisplayVariant)."""
	shown = client('cn').show_level(level)
	if shown is None:
		return '？？？'
	n, rank = shown
	key = coder(CODER[rank if rank < 4 else 0])
	if lang == 'zh-cn':
		s = {r['id']: r['lang'] for r in g.cn('language_coder')}[CODER[rank if rank < 4 else 0]]
	else:
		s = g.text(key, GLK[lang])
	return s.replace('%d', str(n))


L = {
	'en': dict(dir='', sep=', ', and_=' and ', colon=': ', dot=' · ', paren=' ({x})', num='{:,}', bars='{hp} × {n} bars',
		group='Enemies', head=('Field', 'Value'), rows=('Afflatus', 'Damage', 'Met in'), skillset='Skill set {n}', skills='Skills',
		stages='Stages', stcols=('Stage', 'Mode', 'Level', 'HP', 'Skill set'), descr='Description', statuses='Statuses', names='Names',
		namecols=('English', 'Simplified Chinese', 'Traditional Chinese', 'Japanese', 'Korean'), rank='Rank {n}',
		wcols=('Wave', 'Enemy', 'Afflatus', 'Damage', 'Level', 'HP', 'Count'), wave='{n}',
		nocount='A boss without a count is in the wave\'s list of bosses but not on the {info} screen.',
		resource='Resource stages', bosses_story='Main story bosses I', bosses_story2='Main story bosses II', bosses_res='Resource stage bosses',
		lineup='{code} enemies', res_lineup='Resource stage enemies',
		icols=('Boss', 'Afflatus', 'Damage', 'Met in'), also='Also met in', mainland='{n} (mainland China client only)',
		desc_boss=['{name} is {aff}boss that deals {dmg} DMG, met in {where}.', '{name} is {aff}boss met in {where}.', '{name} is {aff}boss.'],
		aff='{a} ', desc_story='Reverse: 1999 has {n} bosses in main-story chapters {a} to {b}.',
		desc_res='Reverse: 1999 has {n} bosses in its {k} kinds of resource stage.',
		desc_lineup=['{code} {chapter} has {n} battle stages in Story Mode and {h} in Hard Mode, with {b} bosses.', '{code} has {n} battle stages in Story Mode and {h} in Hard Mode, with {b} bosses.'],
		desc_reslineup='The {k} kinds of resource stage hold {n} battle stages, with {b} bosses.',
		cav_boss='Level and HP are those of each stage: the same boss has other values in another stage or mode.',
		cav_bars='The HP shown is that of one HP bar; the boss has {n} bars, each with that HP.',
		cav_variants='The skills of {name} differ from stage to stage.',
		cav_story='A boss without a link is in the mainland China client only; its name is the mainland one.',
		cav_story1='Many bosses are met in more than one chapter, or in both Story and Hard Mode, at different levels and HP.',
		cav_res='A boss met in several stages of one kind has a stronger form in the later stages.',
		cav_lineup='A Hard Mode stage carries the code of the Story Mode stage it follows, with its own enemies, levels and HP.',
		cav_nocount='A boss without a count is in the wave\'s list of bosses but not on the Enemy info screen.',
		gl_aff='global client: {a}', difforder='The global client lists wave {w} in the order {x}.', diffaff='In the global client, {name} in {stage} has the Afflatus {a}.', diff='Edition differences', difflevel='The global client gives {stage} {what}.',
		src_cn='re1999-data, mainland client {cn}: {f}', src_gl='re1999-data-global, global client {gl}: {f} and the text in each language',
		src_lua='re1999-data, mainland client {cn}: CharacterDataConfig.lua (the HP of an enemy)',
		src_story='Reverse: 1999 Story Compendium, commit {c}: the order of the main-story stages (stage codes)',
		fandom='Reverse: 1999 Wiki (Fandom), {p}, revision {r}',
		issue='Issue {n}',
		battle='Battle {n}',
		src_mode='re1999-data, mainland client {cn}: {f} ({m})',
		mbosses='{m} bosses',
		menemies='{m} enemies',
		rcols=('Round', 'Mainland China client', 'Global client'),
		span='{a} to {b}',
		open='from {a}',
		lcols=('Layer', 'Battle', 'Boss', 'Afflatus', 'Damage', 'Level', 'HP'),
		mcols=('Target', 'Boss'),
		mainland_head='Mainland China client only',
		hp_or=' or ',
		desc_manes='{m} has {n} targets, each one battle against a boss with {hp} HP.',
		desc_bmanes='{m} has {n} bosses, {g} of them in the global client.',
		desc_isle='{m} has {n} battle layers, {per} for each of its {t} {mm}s.',
		desc_bisle='{m} has {n} bosses in the layers of its {t} {mm}s.',
		desc_ww='{m} issues {a} to {b} have {n} layers of two battles each, with {k} bosses.',
		cav_manes='A target that returns in a later activity keeps the same enemies, levels and HP.',
		cav_isle='A {mm} is an ally the player levels up on {m}, not an enemy of its battles.',
		cav_ww='Issues {x} are in the mainland China client only.',
		missues='{m} issues', mbosses_n='{m} bosses {r}', firstmet='First met',
		desc_bww='{n} bosses met only in {only}, first met in {m} issues {a} to {b}.', both_ww='{l} and {u}',
		cav_bww='A boss can have another Afflatus in each issue.'),
	'zh-tw': dict(dir='zh-tw/', sep='、', and_='與', colon='：', dot='・', paren='（{x}）', num='{:,}', bars='{hp} × {n} 條',
		group='敵人', head=('項目', '內容'), rows=('靈感', '創傷類型', '出現章節'), skillset='技能組 {n}', skills='技能',
		stages='關卡', stcols=('關卡', '模式', '等級', '生命', '技能組'), descr='簡介', statuses='狀態', names='名稱',
		namecols=('英文', '簡體中文', '繁體中文', '日文', '韓文'), rank='{n} 階',
		wcols=('波次', '敵人', '靈感', '創傷類型', '等級', '生命', '數量'), wave='{n}',
		nocount='沒有數量的首領列在該波的首領名單中，但不在{info}畫面上。',
		resource='資源關卡', bosses_story='主線首領 I', bosses_story2='主線首領 II', bosses_res='資源關卡首領',
		lineup='{code} 敵人', res_lineup='資源關卡敵人',
		icols=('首領', '靈感', '創傷類型', '出現章節'), also='其他出現處', mainland='{n}（僅中國大陸版用戶端）',
		desc_boss=['{name}是{aff}首領，造成{dmg}創傷，出現於{where}。', '{name}是{aff}首領，出現於{where}。', '{name}是{aff}首領。'],
		aff='{a}靈感', desc_story='重返未來：1999 主線 {a} 至 {b} 章共有 {n} 名首領。',
		desc_res='重返未來：1999 的 {k} 種資源關卡共有 {n} 名首領。',
		desc_lineup=['{code} {chapter}的故事模式有 {n} 個戰鬥關卡，厄險模式有 {h} 個，首領 {b} 名。', '{code} 的故事模式有 {n} 個戰鬥關卡，厄險模式有 {h} 個，首領 {b} 名。'],
		desc_reslineup='{k} 種資源關卡共有 {n} 個戰鬥關卡，首領 {b} 名。',
		cav_boss='等級與生命依關卡而定：同一首領在其他關卡或模式的數值不同。',
		cav_bars='所列生命是一條生命條的生命；此首領有 {n} 條，每條都是這個數值。',
		cav_variants='{name}的技能依關卡而異。',
		cav_story='沒有連結的首領只在中國大陸版用戶端中，名稱為中國大陸版的名稱。',
		cav_story1='許多首領出現在不只一章，或同時出現在故事模式與厄險模式，等級與生命各不相同。',
		cav_res='在同一種資源關卡的多個關卡出現的首領，後面的關卡較強。',
		cav_lineup='厄險模式關卡沿用其前置故事模式關卡的代號，敵人、等級與生命各自不同。',
		cav_nocount='沒有數量的首領列在該波的首領名單中，但不在敵方資訊畫面上。',
		gl_aff='國際版用戶端：{a}', difforder='國際版用戶端的第 {w} 波依序為{x}。', diffaff='國際版用戶端中，{stage}的{name}的靈感為{a}。', diff='版本差異', difflevel='國際版用戶端的 {stage} 為{what}。',
		src_cn='re1999-data，中國大陸版用戶端 {cn}：{f}', src_gl='re1999-data-global，國際版用戶端 {gl}：{f}與各語言的文字',
		src_lua='re1999-data，中國大陸版用戶端 {cn}：CharacterDataConfig.lua（敵人的生命）',
		src_story='Reverse: 1999 Story Compendium，commit {c}：主線關卡的順序（關卡代號）',
		fandom='Reverse: 1999 Wiki (Fandom)：{p}，修訂版本 {r}',
		issue='第 {n} 期',
		battle='戰鬥 {n}',
		src_mode='re1999-data，中國大陸版用戶端 {cn}：{f}（{m}）',
		mbosses='{m}首領',
		menemies='{m}敵人',
		rcols=('輪次', '中國大陸版用戶端', '國際版用戶端'),
		span='{a} 至 {b}',
		open='{a} 起',
		lcols=('層', '戰鬥', '首領', '靈感', '創傷類型', '等級', '生命'),
		mcols=('目標', '首領'),
		mainland_head='僅中國大陸版用戶端',
		hp_or=' 或 ',
		desc_manes='{m}有 {n} 個目標，每個是與一名生命 {hp} 的首領的一場戰鬥。',
		desc_bmanes='{m}共有 {n} 名首領，其中 {g} 名在國際版用戶端中。',
		desc_isle='{m}共有 {n} 個戰鬥層，{t} 個{mm}各 {per} 層。',
		desc_bisle='{m}的 {t} 個{mm}的戰鬥層共有 {n} 名首領。',
		desc_ww='{m}第 {a} 至 {b} 期共 {n} 層，每層兩場戰鬥，首領 {k} 名。',
		cav_manes='目標在之後的活動再次出現時，敵人、等級與生命不變。',
		cav_isle='{mm}是玩家在{m}培養的我方助戰，不是其戰鬥中的敵人。',
		cav_ww='第 {x} 期只在中國大陸版用戶端中。',
		missues='{m}各期', mbosses_n='{m}首領 {r}', firstmet='首次出現',
		desc_bww='只在{only}出現的首領 {n} 名，首次出現於{m}第 {a} 至 {b} 期。', both_ww='{l}與{u}',
		cav_bww='同一名首領在各期的靈感可能不同。'),
	'ja': dict(dir='ja/', sep='、', and_='と', colon='：', dot='・', paren='（{x}）', num='{:,}', bars='{hp} × {n}本',
		group='敵', head=('項目', '内容'), rows=('本源', 'ダメージタイプ', '登場する章'), skillset='スキルセット {n}', skills='スキル',
		stages='ステージ', stcols=('ステージ', 'モード', 'レベル', 'HP', 'スキルセット'), descr='紹介', statuses='状態', names='名前',
		namecols=('英語', '簡体字中国語', '繁体字中国語', '日本語', '韓国語'), rank='ランク{n}',
		wcols=('ウェーブ', '敵', '本源', 'ダメージタイプ', 'レベル', 'HP', '数'), wave='{n}',
		nocount='数のないボスは、そのウェーブのボス一覧にあるが、{info}画面には表示されない。',
		resource='資源ステージ', bosses_story='メインストーリーのボス I', bosses_story2='メインストーリーのボス II', bosses_res='資源ステージのボス',
		lineup='{code} の敵', res_lineup='資源ステージの敵',
		icols=('ボス', '本源', 'ダメージタイプ', '登場する章'), also='ほかの登場先', mainland='{n}（中国本土版クライアントのみ）',
		desc_boss=['{name}は{where}に登場する{aff}ボスで、{dmg}ダメージを与える。', '{name}は{where}に登場する{aff}ボス。', '{name}は{aff}ボス。'],
		aff='{a}本源の', desc_story='リバース：1999 のメインストーリー {a}〜{b} のボスは{n}体。',
		desc_res='リバース：1999 の資源ステージ {k} 種類のボスは{n}体。',
		desc_lineup=['{code} {chapter}にはストーリーの戦闘ステージが{n}、デンジャラスが{h}あり、ボスは{b}体。', '{code} にはストーリーの戦闘ステージが{n}、デンジャラスが{h}あり、ボスは{b}体。'],
		desc_reslineup='資源ステージ {k} 種類には戦闘ステージが{n}あり、ボスは{b}体。',
		cav_boss='レベルとHPはステージごとの値で、同じボスでもほかのステージやモードでは値が違う。',
		cav_bars='記したHPはHPゲージ1本分で、このボスには同じHPのゲージが{n}本ある。',
		cav_variants='{name}のスキルはステージによって違う。',
		cav_story='リンクのないボスは中国本土版クライアントにのみいて、名前は中国本土版のもの。',
		cav_story1='多くのボスは複数の章や、ストーリーとデンジャラスの両方に登場し、レベルとHPはそれぞれ違う。',
		cav_res='同じ種類の資源ステージの複数のステージに登場するボスは、後のステージほど強い。',
		cav_lineup='デンジャラスのステージは、前のストーリーのステージのコードを持ち、敵・レベル・HPはそれぞれ違う。',
		cav_nocount='数のないボスは、そのウェーブのボス一覧にあるが、敵情報画面には表示されない。',
		gl_aff='グローバル版クライアント：{a}', difforder='グローバル版クライアントでは、ウェーブ{w}の並びは{x}。', diffaff='グローバル版クライアントでは、{stage}の{name}の本源は{a}。', diff='版による違い', difflevel='グローバル版クライアントでは {stage} は{what}。',
		src_cn='re1999-data、中国本土版クライアント {cn}：{f}', src_gl='re1999-data-global、グローバル版クライアント {gl}：{f}と各言語のテキスト',
		src_lua='re1999-data、中国本土版クライアント {cn}：CharacterDataConfig.lua（敵のHP）',
		src_story='Reverse: 1999 Story Compendium、commit {c}：メインストーリーのステージの順序（ステージコード）',
		fandom='Reverse: 1999 Wiki (Fandom)、{p}、版 {r}',
		issue='第{n}期',
		battle='バトル{n}',
		src_mode='re1999-data、中国本土版クライアント {cn}：{f}（{m}）',
		mbosses='{m}のボス',
		menemies='{m}の敵',
		rcols=('ラウンド', '中国本土版クライアント', 'グローバル版クライアント'),
		span='{a}〜{b}',
		open='{a}〜',
		lcols=('層', 'バトル', 'ボス', '本源', 'ダメージタイプ', 'レベル', 'HP'),
		mcols=('ターゲット', 'ボス'),
		mainland_head='中国本土版クライアントのみ',
		hp_or='または',
		desc_manes='{m}のターゲットは{n}で、それぞれHP{hp}のボスとの1戦。',
		desc_bmanes='{m}のボスは{n}体で、うち{g}体がグローバル版クライアントにいる。',
		desc_isle='{m}には戦闘の層が{n}あり、{t}体の{mm}ごとに{per}層。',
		desc_bisle='{m}の{t}体の{mm}の層に登場するボスは{n}体。',
		desc_ww='{m}の第{a}〜{b}期は計{n}層で、各層2戦、ボスは{k}体。',
		cav_manes='後の活動で再登場するターゲットは、敵・レベル・HPが変わらない。',
		cav_isle='{mm}はプレイヤーが{m}で育成する味方で、その戦闘の敵ではない。',
		cav_ww='第{x}期は中国本土版クライアントにのみある。',
		missues='{m}の各期', mbosses_n='{m}のボス {r}', firstmet='初登場',
		desc_bww='{only}にのみ登場するボス{n}体で、{m}の第{a}〜{b}期に初登場する。', both_ww='{l}と{u}',
		cav_bww='同じボスでも期ごとに本源が異なることがある。'),
	'ko': dict(dir='ko/', sep=', ', and_=' 및 ', colon=': ', dot=' · ', paren=' ({x})', num='{:,}', bars='{hp} × {n}줄',
		group='적', head=('항목', '내용'), rows=('영감', '피해 유형', '등장 챕터'), skillset='스킬 세트 {n}', skills='스킬',
		stages='스테이지', stcols=('스테이지', '모드', '레벨', 'HP', '스킬 세트'), descr='소개', statuses='상태', names='이름',
		namecols=('영어', '간체 중국어', '번체 중국어', '일본어', '한국어'), rank='{n}단계',
		wcols=('웨이브', '적', '영감', '피해 유형', '레벨', 'HP', '수'), wave='{n}',
		nocount='수가 없는 보스는 그 웨이브의 보스 목록에 있지만 {info} 화면에는 나오지 않는다.',
		resource='자원 스테이지', bosses_story='메인 스토리 보스 I', bosses_story2='메인 스토리 보스 II', bosses_res='자원 스테이지 보스',
		lineup='{code} 적', res_lineup='자원 스테이지 적',
		icols=('보스', '영감', '피해 유형', '등장 챕터'), also='다른 등장처', mainland='{n} (중국 본토 클라이언트만)',
		desc_boss=['{name}{neun} {where}에 등장하며 {dmg} 피해를 주는 {aff}보스다.', '{name}{neun} {where}에 등장하는 {aff}보스다.', '{name}{neun} {aff}보스다.'],
		aff='{a} 영감 ', desc_story='리버스: 1999 메인 스토리 {a}~{b}의 보스는 {n}명이다.',
		desc_res='리버스: 1999 자원 스테이지 {k}종류의 보스는 {n}명이다.',
		desc_lineup=['{code} {chapter}에는 스토리 모드 전투 스테이지 {n}개와 하드 모드 {h}개가 있고, 보스는 {b}명이다.', '{code}에는 스토리 모드 전투 스테이지 {n}개와 하드 모드 {h}개가 있고, 보스는 {b}명이다.'],
		desc_reslineup='자원 스테이지 {k}종류에는 전투 스테이지 {n}개가 있고, 보스는 {b}명이다.',
		cav_boss='레벨과 HP는 스테이지마다의 값이며, 같은 보스라도 다른 스테이지나 모드에서는 값이 다르다.',
		cav_bars='표시한 HP는 HP 게이지 한 줄의 값이며, 이 보스는 같은 HP의 게이지가 {n}줄 있다.',
		cav_variants='{name}의 스킬은 스테이지마다 다르다.',
		cav_story='링크가 없는 보스는 중국 본토 클라이언트에만 있으며, 이름은 중국 본토의 것이다.',
		cav_story1='많은 보스가 여러 챕터에, 또는 스토리 모드와 하드 모드 모두에 등장하며, 레벨과 HP는 각각 다르다.',
		cav_res='같은 종류의 자원 스테이지 여러 곳에 나오는 보스는 뒤의 스테이지일수록 강하다.',
		cav_lineup='하드 모드 스테이지는 앞선 스토리 모드 스테이지의 코드를 쓰며, 적과 레벨, HP는 각각 다르다.',
		cav_nocount='수가 없는 보스는 그 웨이브의 보스 목록에 있지만 적군 정보 화면에는 나오지 않는다.',
		gl_aff='글로벌 클라이언트: {a}', difforder='글로벌 클라이언트에서 웨이브 {w}의 순서는 {x}이다.', diffaff='글로벌 클라이언트에서 {stage}의 {name} 영감은 {a}이다.', diff='서비스별 차이', difflevel='글로벌 클라이언트에서 {stage}{neun} {what}이다.',
		src_cn='re1999-data, 중국 본토 클라이언트 {cn}: {f}', src_gl='re1999-data-global, 글로벌 클라이언트 {gl}: {f} 및 각 언어의 텍스트',
		src_lua='re1999-data, 중국 본토 클라이언트 {cn}: CharacterDataConfig.lua(적의 HP)',
		src_story='Reverse: 1999 Story Compendium, commit {c}: 메인 스토리 스테이지의 순서(스테이지 코드)',
		fandom='Reverse: 1999 Wiki (Fandom), {p}, 판 {r}',
		issue='{n}회차',
		battle='전투 {n}',
		src_mode='re1999-data, 중국 본토 클라이언트 {cn}: {f}({m})',
		mbosses='{m} 보스',
		menemies='{m} 적',
		rcols=('라운드', '중국 본토 클라이언트', '글로벌 클라이언트'),
		span='{a}~{b}',
		open='{a}~',
		lcols=('층', '전투', '보스', '영감', '피해 유형', '레벨', 'HP'),
		mcols=('대상', '보스'),
		mainland_head='중국 본토 클라이언트만',
		hp_or=' 또는 ',
		desc_manes='{m}의 대상은 {n}개이며, 각각 HP {hp}인 보스와의 전투 하나다.',
		desc_bmanes='{m}의 보스는 {n}명이며, 그중 {g}명이 글로벌 클라이언트에 있다.',
		desc_isle='{m}에는 전투 층이 {n}개 있으며, {t}개 {mm}마다 {per}층이다.',
		desc_bisle='{m}의 {t}개 {mm}의 층에 나오는 보스는 {n}명이다.',
		desc_ww='{m} {a}~{b}회차는 모두 {n}층이며, 층마다 전투 2번, 보스는 {k}명이다.',
		cav_manes='나중 활동에 다시 나오는 대상은 적, 레벨, HP가 같다.',
		cav_isle='{mm}은 플레이어가 {m}에서 육성하는 아군이며, 그 전투의 적이 아니다.',
		cav_ww='{x}회차는 중국 본토 클라이언트에만 있다.',
		missues='{m} 회차', mbosses_n='{m} 보스 {r}', firstmet='첫 등장',
		desc_bww='{only}에만 등장하는 보스 {n}명으로, {m} {a}~{b}회차에 처음 등장한다.', both_ww='{l}·{u}',
		cav_bww='같은 보스라도 회차마다 영감이 다를 수 있다.'),
}
LIMIT = {'en': 110, 'zh-tw': 70, 'zh-cn': 70, 'ja': 70, 'ko': 70}
FILES = 'episode.json, battle.json, monster_group.json, monster.json, monster_skill_template.json, monster_template.json, monster_instance.json, monster_sub.json, monster_level.json, monster_job.json, fight_monster_unique_index.json, skill.json, skill_effect.json, skill_eff_desc.json, const.json, language_coder.json'
SIMPLIFIED_TITLES = {'bosses-story': '主线首领 I', 'bosses-story-2': '主线首领 II', 'bosses-resource': '资源关卡首领', 'resource-stages': '资源关卡敌人', 'lineup': '{code} 敌人'}
_CONV = None  # the zh-tw -> zh-cn converter of scripts/to-zh-cn.py, set by write_zh_cn()


def lab(lang):
	"""Labels of a language; zh-cn's are the Traditional ones converted as scripts/to-zh-cn.py converts pages."""
	if lang != 'zh-cn':
		return L[lang]
	return {k: ([_CONV(x) for x in v] if isinstance(v, (list, tuple)) else _CONV(v) if isinstance(v, str) else v)
		for k, v in L['zh-tw'].items()} | {'dir': 'zh-cn/'}


def gtext(key, lang):
	"""A global-client string in a page language (zh-cn: not used for game text)."""
	return g.text(key, GLK[lang]) if key else ''


def mname(mid, lang):
	"""An enemy's name in a page language: the mainland client's for zh-cn, else the global client's."""
	if lang == 'zh-cn' or mid not in client('gl').monster:
		return g.clean(client('cn').name(mid))
	return gtext(client('gl').name(mid), lang)


def num(n, lang):
	return lab(lang)['num'].format(n)


def q(s):
	return s.replace('\\', '\\\\').replace('"', '\\"')


def join_and(items, lang):
	"""`A, B and C` in a page language."""
	t = lab(lang)
	items = list(items)
	return items[0] if len(items) == 1 else t['sep'].join(items[:-1]) + t['and_'] + items[-1]


def fit(lang, options, **kw):
	for o in options:
		s = o.format(**kw)
		if len(s) <= LIMIT[lang]:
			return s
	return options[-1].format(**kw)


def afflatus(career, lang):
	import scaffold as s
	if career not in AFFLATUS:
		return '—'
	return s.L['zh-tw' if lang == 'zh-cn' else lang]['afflatus'][AFFLATUS[career]] if lang != 'zh-cn' else _CONV(s.L['zh-tw']['afflatus'][AFFLATUS[career]])


def damage(d, lang):
	import scaffold as s
	v = s.L['zh-tw' if lang == 'zh-cn' else lang]['damage'][DAMAGE[d]]
	return _CONV(v) if lang == 'zh-cn' else v


def chapter_name(cid, lang):
	if lang == 'zh-cn' or not client('gl').episode or cid in MAINLAND:
		return g.cn_row('chapter', cid)['name']
	return g.gl_text('chapter', cid, 'name', GLK[lang])


def chapter_code(cid):
	return g.cn_row('chapter', cid % 100 + 100 if cid < 400 else cid)['chapterIndex']


def stage_name(eid, lang):
	if lang == 'zh-cn':
		return client('cn').episode[eid]['name']
	return g.gl_text('episode', eid, 'name', GLK[lang])


def stage_label(a, lang):
	"""`1ST-04` for a main-story stage, `LP-01` for a resource stage; in a mode, the target, the tower and
	layer, or the issue, layer and battle."""
	if is_mode(a):
		return mode_stage(a['stage'], lang)
	return stage_codes().get(a['base'], str(a['base']))


def gl_or_cn(key, cn_name, lang):
	"""A name of the global client in a page language, or the mainland name (zh-cn, or a global key missing)."""
	if lang == 'zh-cn' or not key:
		return cn_name
	return gtext(key, lang)


def mode_stage(st, lang):
	t = lab(lang)
	if st['mode'] == 'manes':
		return gl_or_cn(st['target']['key'], st['target']['name'], lang)
	if st['mode'] == 'isle':
		return f"{gl_or_cn(st['tower']['key'], st['tower']['name'], lang)} {st['layer']['index']}"
	return f"{t['issue'].format(n=st['issue']['issue'])} {st['layer']['scene']}{t['dot']}{t['battle'].format(n=st['half'])}"


def mode_label(a, lang):
	t = lab(lang)
	if is_mode(a):
		if a['chapter'] == 'manes':
			return em.activity_name(a['stage']['target']['activity'], lang)
		return em.mode_name(a['chapter'], lang)
	if a['place'][0] == 'resource':
		out = chapter_name(a['chapter'], lang)
	else:
		out = word('hard' if a['hard'] else 'story', lang)
	if a['first']:
		out += t['dot'] + word('first', lang)
	return out


def hp_text(mid, lang):
	hp, bars = client('cn').hp(mid)
	assert hp == int(hp), f'monster {mid}: HP {hp} is not whole'
	s = num(int(hp), lang)
	return lab(lang)['bars'].format(hp=s, n=bars) if bars > 1 else s


# ---------------------------------------------------------------- game text

class GameText:
	"""Skill names, skill text and status terms of one client in one page language."""

	def __init__(self, lang):
		self.lang = lang
		self.c = client('cn' if lang == 'zh-cn' else 'gl')
		self.terms = {}
		for r in (g.cn if lang == 'zh-cn' else g.gl)('skill_eff_desc'):
			n, d = self.s(r['name']), self.s(r['desc'])
			if d and n not in self.terms:
				self.terms[n] = d

	def s(self, v):
		return g.clean(v) if self.lang == 'zh-cn' else gtext(v, self.lang)

	def raw(self, v):
		"""A string with the client's markup kept (for profile.inline)."""
		if self.lang == 'zh-cn':
			return v or ''
		return g._lang(g.LANG_FILE[GLK[self.lang]]).get(v, '') if v else ''

	def skill(self, sid, who):
		sk = self.c.skill.get(sid)
		eff = self.c.skill_effect(sid)
		if not sk or not eff:
			return None
		desc = self.raw(eff['desc']).replace('\r', '').replace('{name}', who)
		desc = re.sub(r'<id:\d+>', '', desc)
		if re.search(r'▩|%s|\{\w*\}', desc):
			raise SystemExit(f'skill {sid} {self.lang}: unresolved mark in {desc[:80]!r}')
		if not desc.strip():
			return None
		return {'id': sid, 'name': self.s(sk['name']), 'desc': desc}


def lines(desc):
	import profile as pf
	return [pf.inline(x) for x in desc.split('\n') if x.strip()]


def entry(label, desc, lang, indent=''):
	ls = lines(desc)
	colon = lab(lang)['colon']
	first = f'**{label}**{colon}{ls[0]}' if ls else f'**{label}**'
	return [first] + [x for line in ls[1:] for x in ('', indent + line)]


def term(s, lang):
	import profile as pf
	return pf.one_line(re.sub(r'<id:\d+>', '', s or ''), 'zh-cn' if lang == 'zh-cn' else lang)


def skill_sections(mid, lang, gt, level='###'):
	"""The passives, incantations and Ultimate of one monster as Markdown, and the texts read."""
	t = lab(lang)
	c = client('cn')
	who = mname(mid, lang)
	out, texts = [], []
	ps = [x for x in (gt.skill(p, who) for p in c.passives(mid)) if x]
	if ps:
		out += ['', f'{level} {word("passive", lang)}']
		for x in ps:
			out += [''] + entry(term(x['name'], lang), x['desc'], lang)
			texts.append(x['desc'])
	cards = []
	for ranks in c.actives(mid):
		forms = [(r, gt.skill(sid, who)) for r, sid in enumerate(ranks, 1)]
		forms = [(r, x) for r, x in forms if x]
		if forms:
			cards.append(forms)
	if cards:
		out += ['', f'{level} {word("incantation", lang)}']
		for forms in cards:
			for r, x in forms:
				out += [''] + entry(f'{term(x["name"], lang)}{t["dot"]}{t["rank"].format(n=r)}', x['desc'], lang)
				texts.append(x['desc'])
	us = [x for x in (gt.skill(u, who) for u in c.ultimates(mid)) if x]
	if us:
		out += ['', f'{level} {word("ultimate", lang)}']
		for x in us:
			out += [''] + entry(term(x['name'], lang), x['desc'], lang)
			texts.append(x['desc'])
	return out, texts


def statuses(texts, lang, gt):
	"""The terms the texts name in brackets, with the client's description, and the terms those name."""
	shown, found, todo = set(), [], list(texts)
	while todo:
		for a, b in re.findall(r'【([^】]+)】|\[([^\]]+)\]', todo.pop(0) or ''):
			name = re.sub(r'<id:\d+>|<[^>]+>', '', a or b)
			desc = gt.terms.get(name)
			if desc and desc.strip() and name not in shown:
				shown.add(name)
				found.append((name, desc))
				todo.append(desc)
	return found


# ---------------------------------------------------------------- boss pages

def signature(mid):
	c = client('cn')
	return (c.field(mid, 'career'), c.field(mid, 'dmgType'), tuple(c.passives(mid)), tuple(map(tuple, c.actives(mid))), tuple(c.ultimates(mid)))


def all_titles(lang):
	"""Titles of the site's other pages in a language (not the enemy pages)."""
	d = DOCS / f'{lang}/' if lang != 'en' else DOCS
	out = set()
	for p in d.rglob('*.md'):
		rel = p.relative_to(DOCS).parts
		if lang == 'en' and rel[0] in ('zh-tw', 'zh-cn', 'ja', 'ko'):
			continue
		if 'enemies' in rel:
			continue
		m = re.search(r'^title: "?(.*?)"?$', p.read_text(), flags=re.M)
		if m:
			out.add(m.group(1))
	return out


def boss_names(p, lang):
	"""The page's name in a language: the stem for parts, else the name."""
	if p['stem']:
		return p['stem'][lang]
	if lang == 'zh-cn':
		return g.clean(client('cn').name(p['apps'][0]['monster']))
	return text(p['keys'][0], lang)


@functools.cache
def boss_titles():
	"""{slug: {lang: title}}: the name, with the game's word for boss in brackets in every language where a
	name is another page's title in any language."""
	langs = LANGS + ['zh-cn']
	taken = {lang: all_titles(lang) for lang in langs}
	out = {}
	for slug, p in bosses().items():
		if not p['page']:
			continue
		names = {lang: boss_names(p, lang) for lang in langs}
		clash = any(names[lang] in taken[lang] for lang in langs)
		out[slug] = {lang: (names[lang] + L['zh-tw' if lang == 'zh-cn' else lang]['paren'].format(x=word('boss', lang)) if clash else names[lang]) for lang in langs}
	# Two bosses the game names alike in one language (ja: Etiquette and One of Etiquette are both
	# エチケット): the later page takes its English name in brackets there.
	for lang in langs:
		seen = set()
		for slug in out:
			t = out[slug][lang]
			if t in seen:
				out[slug][lang] = t + L['zh-tw' if lang == 'zh-cn' else lang]['paren'].format(x=out[slug]['en'])
			seen.add(t)
	for lang in langs:
		ts = [v[lang] for v in out.values()]
		dup = {x for x in ts if ts.count(x) > 1}
		assert not dup, f'{lang}: boss titles {dup} name more than one page'
	return out


def boss_link(slug, lang, text_=None):
	t = lab(lang)
	return f'[{text_ or boss_titles()[slug][lang]}](/{t["dir"]}enemies/bosses/{slug}/)'


def where(p, lang):
	"""The chapters and resource kinds a boss is met in, in order."""
	seen = []
	for a in p['apps']:
		k = a['chapter'] if is_mode(a) else a['chapter'] % 100 + 100 if a['chapter'] < 400 else a['chapter']
		if k not in seen:
			seen.append(k)
	return seen


def where_text(k, lang, link=False):
	t = lab(lang)
	if k in em.MODES:
		n = em.mode_name(k, lang)
		return f'[{n}](/{t["dir"]}enemies/{em.PAGE[k]}/)' if link else n
	if k in RESOURCE:
		n = chapter_name(k, lang)
		return f'[{n}](/{t["dir"]}enemies/resource-stages/)' if link else n
	code = chapter_code(k)
	if link and k not in MAINLAND:
		return f'[{code} {chapter_name(k, lang)}](/{t["dir"]}enemies/{code.lower()}/)'
	return code


def where_short(k, lang):
	"""A chapter code or resource kind linked to its line-up page (no page for 14TH)."""
	t = lab(lang)
	if k in em.MODES:
		return where_text(k, lang, link=True)
	if k in MAINLAND:
		return chapter_code(k)
	n = chapter_name(k, lang) if k in RESOURCE else chapter_code(k)
	return f'[{n}](/{t["dir"]}enemies/{"resource-stages" if k in RESOURCE else chapter_code(k).lower()}/)'


def sources(lang, story=True, fandom=(), modes=()):
	"""The page's sources: the tables (with those of each endgame mode in `modes`), the Lua files read, the
	Story Compendium for the stage codes, the Fandom pages whose HP the module checks."""
	import scaffold as s
	t = lab(lang)
	pin = json.loads((ROOT / 'records' / 'story.json').read_text())
	files = ', '.join([FILES] + [em.TABLES[m] for m in em.MODES if m in modes])
	lua = f'https://github.com/St-Pavlov-Foundation/re1999-data/blob/{s.CN["commit"]}/data/lua/'
	out = [(t['src_cn'].format(cn=s.CN['build'], f=files), g.CN_JSON.replace('/blob/', '/tree/').rstrip('/')),
		(t['src_lua'].format(cn=s.CN['build']), lua + 'modules/logic/character/config/CharacterDataConfig.lua')]
	for m in em.MODES:
		if m in modes:
			out += [(t['src_mode'].format(cn=s.CN['build'], f=f.rsplit('/', 1)[1], m=em.mode_name(m, lang)), lua + f) for f in em.LUA[m]]
	out.append((t['src_gl'].format(gl=s.GL['build'], f=files), g.GL_JSON.replace('/blob/', '/tree/').rstrip('/')))
	if story:
		out.append((t['src_story'].format(c=pin['commit'][:7]), f'https://github.com/{pin["repo"]}/tree/{pin["commit"]}'))
	for page in fandom:
		u = FANDOM_PAGES[page]
		out.append((t['fandom'].format(p=f'{page} (Enemy)', r=u.rsplit('=', 1)[1]), u))
	return out


def fm(lang, title, desc, caveat, aliases, srcs):
	import scaffold as s
	applies = s.L['zh-tw']['applies_gl'] if lang == 'zh-cn' else s.L[lang]['applies_gl']
	if lang == 'zh-cn':
		applies = _CONV(applies)
	aliases = [a for a in dict.fromkeys(aliases) if a != title]
	assert len(desc) <= LIMIT[lang], f'{lang} description too long ({len(desc)}): {desc}'
	out = ['---', f'title: "{q(title)}"', f'description: "{q(desc)}"', f'appliesTo: "{q(applies)}"', f'caveat: "{q(caveat)}"',
		f'lastVerified: {VERIFIED}']
	if aliases:
		out.append('aliases:\n' + '\n'.join(f'  - "{q(a)}"' for a in aliases))
	out.append('sources:\n' + '\n'.join(f'  - title: "{q(x)}"\n    url: {u}' for x, u in srcs))
	return '\n'.join(out + ['---', ''])


def name_row(mids, lang, key=None):
	"""English, Simplified (mainland), Traditional, Japanese and Korean names of a monster. key: the
	global name key, for a monster that only the mainland client has (name_key)."""
	m = mids[0]
	key = key or client('gl').name(m)
	return [text(key, 'en'), g.clean(client('cn').name(m)), text(key, 'zh-tw'), text(key, 'ja'), text(key, 'ko')]


def boss_page(slug, lang):
	import story
	p = bosses()[slug]
	t = lab(lang)
	titles = boss_titles()[slug]
	title = titles[lang]
	gt = GameText(lang)
	c = client('cn')
	apps = p['apps']
	# Sections: one per part (Converged Mind), else one per skill set.
	if p['stem']:
		units = [(name_key(a['monster']), a) for a in apps]
		order = list(dict.fromkeys(k for k, _ in units))
		sections = [(text(k, lang) if lang != 'zh-cn' else g.clean(c.name(next(a['monster'] for kk, a in units if kk == k))), [a for kk, a in units if kk == k]) for k in order]
		for head, rows in sections:
			assert len({signature(a['monster']) for a in rows}) == 1, f'{slug}: a part has more than one skill set'
	else:
		sets = collections.OrderedDict()
		for a in apps:
			sets.setdefault(signature(a['monster']), []).append(a)
		# A skill set of monsters the global client lacks (mainland-only issues) is left out in every
		# language, as the kit of a mainland-only arcanist is: its stages show no skill set.
		kept = [rows for rows in sets.values() if any(a['monster'] in client('gl').monster for a in rows)]
		sections = [(t['skillset'].format(n=k) if len(kept) > 1 else t['skills'], rows) for k, rows in enumerate(kept, 1)]
	set_of = {id(a): k for k, (_, rows) in enumerate(sections, 1) for a in rows}
	careers = list(dict.fromkeys(c.field(a['monster'], 'career') for a in apps))
	dmgs = list(dict.fromkeys(c.field(a['monster'], 'dmgType') for a in apps))
	affs = [afflatus(x, lang) for x in careers]
	wheres = where(p, lang)
	# Description (answer line)
	# A boss of more than two Afflatus (Limbo and Lucidscape set each issue's) is named without them.
	named = [x for x in affs if x != '—']
	aff_words = join_and(named, lang) if 0 < len(named) <= 2 else ''
	aff_phrase = t['aff'].format(a=aff_words) if aff_words else ''
	bare = 'a ' if lang == 'en' else ''
	if lang == 'en':
		aff_phrase = ('an ' if aff_phrase[:1] in 'AEIOU' and aff_phrase else 'a ') + aff_phrase
	kw = dict(name=title, aff=aff_phrase, dmg=join_and([damage(d, lang) for d in dmgs], lang), where=join_and([where_text(k, lang) for k in wheres], lang))
	if lang in ('zh-tw', 'zh-cn', 'ja'):  # a space between a chapter code and Chinese or Japanese text
		w = re.sub(r'(?<=[0-9A-Z])(?=[^\x00-\x7f])|(?<=[^\x00-\x7f])(?=[0-9A-Z])', ' ', kw['where'])
		kw['where'] = (' ' if re.match(r'[0-9A-Z]', w) else '') + w + (' ' if lang == 'ja' and re.search(r'[0-9A-Z]$', w) else '')
	if lang == 'ko':
		kw['neun'] = story.neun(title)
	cands = [o.format(**kw) for o in t['desc_boss'][:2]]
	if aff_phrase != bare:  # the same without the Afflatus, before the shortest form
		cands += [o.format(**{**kw, 'aff': bare}) for o in t['desc_boss'][:2]]
	desc = next((x for x in cands if len(x) <= LIMIT[lang]), t['desc_boss'][2].format(**kw))
	if lang == 'en' and 'boss' not in desc:
		raise SystemExit(f'{slug}: the description lacks the word boss')
	caveat = t['cav_variants'].format(name=title) if len(sections) > 1 and not p['stem'] else t['cav_boss']
	bars = {c.hp(a['monster'])[1] for a in apps}
	if bars != {1}:
		assert len(bars) == 1, f'{slug}: HP bars differ between stages'
		caveat = t['cav_bars'].format(n=bars.pop())
	aliases = [titles[x] for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')]
	aliases += [boss_names(p, x) for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')]
	if p['stem']:
		for k in p['keys']:
			mid = next(a['monster'] for a in apps if name_key(a['monster']) == k)
			aliases += name_row([mid], lang)
	fandom = [x for x in FANDOM_PAGES if x == text(p['keys'][0], 'en')]
	srcs = sources(lang, story=any(a['place'][0] == 'story' for a in apps), fandom=fandom, modes={a['chapter'] for a in apps if is_mode(a)})
	body = [f'| {t["head"][0]} | {t["head"][1]} |', '| --- | --- |',
		f'| {t["rows"][0]} | {t["sep"].join(affs)} |', f'| {t["rows"][1]} | {t["sep"].join(damage(d, lang) for d in dmgs)} |',
		f'| {t["rows"][2]} | {t["sep"].join(where_text(k, lang, link=True) for k in wheres)} |', '']
	# Stages
	cols = list(t['stcols']) if len(sections) > 1 else list(t['stcols'][:4])
	if p['stem']:
		cols = [t['stcols'][0], word('boss', lang)] + list(t['stcols'][1:4])
	# A boss whose Afflatus or damage differs by stage (Limbo and Lucidscape set each issue's) gives
	# them per stage, after the mode, so the fields row is not read as one boss holding them all.
	by_aff, by_dmg = len(careers) > 1, len(dmgs) > 1
	at = cols.index(t['stcols'][1]) + 1
	cols[at:at] = ([t['rows'][0]] if by_aff else []) + ([t['rows'][1]] if by_dmg else [])
	body += [f'## {t["stages"]}', '', '| ' + ' | '.join(cols) + ' |', '|' + ' --- |' * len(cols)]
	for a in apps:
		cells = [stage_label(a, lang)]
		if p['stem']:
			cells.append(mname(a['monster'], lang))
		cells.append(mode_label(a, lang))
		if by_aff:
			cells.append(afflatus(c.field(a['monster'], 'career'), lang))
		if by_dmg:
			cells.append(damage(c.field(a['monster'], 'dmgType'), lang))
		cells += [level_text(c.monster[a['monster']]['level'], lang), hp_text(a['monster'], lang)]
		if len(sections) > 1 and not p['stem']:
			cells.append(str(set_of.get(id(a), '—')))
		body.append('| ' + ' | '.join(cells) + ' |')
	# In-game description: where all four languages of the global client have it.
	def des(mid):
		if mid not in client('gl').monster:
			return None
		k = client('gl').des(mid)
		if not all(g.text(k, x) for x in ('en', 'zh-TW', 'ja', 'ko')):
			return None
		return g.clean(c.des(mid)) if lang == 'zh-cn' else gtext(k, lang)
	texts = []
	ds = list(dict.fromkeys(d for d in (des(a['monster']) for a in apps) if d))
	shared = not p['stem'] or len(ds) == 1
	if shared:
		if ds:
			body += ['', f'## {t["descr"]}']
			for d in ds:
				body += [''] + ['> ' + x if x else '>' for x in '\n\n'.join(lines(d)).split('\n')]
	for head, rows in sections:
		mid = next((a['monster'] for a in rows if a['monster'] in client('gl').monster), rows[0]['monster'])
		body += ['', f'## {head}']
		if not shared:
			d = des(mid)
			if d:
				body += [''] + ['> ' + x if x else '>' for x in '\n\n'.join(lines(d)).split('\n')]
		elif len(sections) > 1:
			body += ['', t['sep'].join(dict.fromkeys(stage_label(a, lang) + t['dot'] + mode_label(a, lang) for a in rows))]
		part, tx = skill_sections(mid, lang, gt)
		body += part
		texts += tx
	found = statuses(texts, lang, gt)
	if found:
		body += ['', f'## {t["statuses"]}', '']
		for n, d in found:
			e = entry(term(n, lang), d, lang, '  ')
			body += ['- ' + e[0]] + e[1:]
	body += ['', f'## {t["names"]}', '', '| ' + ' | '.join(t['namecols']) + ' |', '| --- | --- | --- | --- | --- |']
	keys = p['keys'] if p['stem'] else p['keys'][:1]
	for k in keys:
		mid = next(a['monster'] for a in sorted(apps, key=lambda a: a['monster'] not in client('gl').monster) if name_key(a['monster']) == k)
		body.append('| ' + ' | '.join(name_row([mid], lang, k)) + ' |')
	# Where the global client gives a stage's monster another Afflatus (enemies.client_notes).
	notes = [t['diffaff'].format(name=mname(a['monster'], lang), stage=stage_label(a, lang), a=afflatus(client_notes()[0]['career'][a['monster']], lang))
		for a in apps if a['monster'] in client_notes()[0]['career']]
	if notes:
		body += ['', f'## {t["diff"]}', ''] + ['- ' + x for x in dict.fromkeys(notes)]
	return fm(lang, title, desc, caveat, aliases, srcs) + '\n'.join(body) + '\n'


# ---------------------------------------------------------------- line-up pages

def lineup_slug(cid):
	return 'resource-stages' if cid in RESOURCE else chapter_code(cid).lower()


def lineup_titles(cid):
	"""{lang: title} of a chapter's line-up page (cid of the Story Mode chapter, or 0 for the resource stages)."""
	if not cid:
		out = {lang: L[lang]['res_lineup'] for lang in LANGS}
		out['zh-cn'] = SIMPLIFIED_TITLES['resource-stages']
		return out
	code = chapter_code(cid)
	out = {lang: L[lang]['lineup'].format(code=code) for lang in LANGS}
	out['zh-cn'] = SIMPLIFIED_TITLES['lineup'].format(code=code)
	return out


def wave_table(a_rows, lang):
	"""One stage's waves as a table; and whether a row has no count."""
	t = lab(lang)
	c = client('cn')
	out = ['| ' + ' | '.join(t['wcols']) + ' |', '|' + ' --- |' * len(t['wcols'])]
	nocount = False
	for a in a_rows:
		mid = a['monster']
		n = mname(mid, lang)
		slug = boss_of(mid) if a['boss'] else None
		if slug:
			n = boss_link(slug, lang, n) + t['paren'].format(x=word('boss', lang))
		elif a['boss']:
			n += t['paren'].format(x=word('boss', lang))
		count = str(a['count']) if a['count'] else '—'
		nocount |= not a['count']
		out.append(f'| {t["wave"].format(n=a["wave"])} | {n} | {aff_cell(mid, lang)} | {damage(c.field(mid, "dmgType"), lang)} | '
			f'{level_text(c.monster[mid]["level"], lang)} | {hp_text(mid, lang)} | {count} |')
	return out, nocount


def stages_of(apps):
	"""Appearances grouped by fight: [(first appearance, rows)] in order."""
	out = collections.OrderedDict()
	for a in apps:
		out.setdefault((a['episode'], a['battle']), []).append(a)
	return [(rows[0], rows) for rows in out.values()]


QUOTES = re.compile(r'["“”「」『』‘’]')


def stage_heading(a, lang):
	"""The heading of a stage, and a line under it: a stage name with quotation marks goes under the
	heading (headings carry none)."""
	t = lab(lang)
	name = stage_name(a['base'], lang)
	first = t['dot'] + word('first', lang) if a['first'] else ''
	if QUOTES.search(name):
		return f'{stage_label(a, lang)}{first}', name
	return f'{stage_label(a, lang)} {name}{first}', None


def lineup_page(cid, lang):
	"""The enemies of one main-story chapter (cid 101-113) or, for cid 0, of the resource stages."""
	t = lab(lang)
	apps = appearances()
	titles = lineup_titles(cid)
	title = titles[lang]
	body, nocount_any = [], False
	if cid:
		parts = [(word('story', lang), [a for a in apps if a['chapter'] == cid]), (word('hard', lang), [a for a in apps if a['chapter'] == cid + 100])]
	else:
		parts = [(chapter_name(r, lang), [a for a in apps if a['chapter'] == r]) for r in RESOURCE]
	bosses_here = []
	for head, rows in parts:
		body += [f'## {head}', '']
		for first, srows in stages_of(rows):
			table, nc = wave_table(srows, lang)
			head_, line_ = stage_heading(first, lang)
			body += [f'### {head_}', ''] + ([line_, ''] if line_ else []) + table + [''] + order_notes(first['battle'], lang)
			if nc:
				body += [t['nocount'].format(info=word('info', lang)), '']
				nocount_any = True
			for a in srows:
				if a['boss'] and boss_of(a['monster']) and boss_of(a['monster']) not in bosses_here:
					bosses_here.append(boss_of(a['monster']))
	n_story = len({a['episode'] for a in apps if a['chapter'] == cid}) if cid else 0
	n_hard = len({a['episode'] for a in apps if a['chapter'] == cid + 100}) if cid else 0
	if cid:
		import story
		kw = dict(code=chapter_code(cid), chapter=chapter_name(cid, lang), n=n_story, h=n_hard, b=len(bosses_here))
		desc = fit(lang, t['desc_lineup'], **kw)
		names = [chapter_name(cid, x) for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')]
	else:
		n = len({a['episode'] for a in apps if a['place'][0] == 'resource'})
		desc = t['desc_reslineup'].format(k=len(RESOURCE), n=n, b=len(bosses_here))
		names = []
	caveat = t['cav_nocount'] if nocount_any else t['cav_lineup']
	if not cid:
		caveat = t['cav_nocount'] if nocount_any else t['cav_res']
	aliases = [titles[x] for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')] + names
	# The table of contents lists the modes or kinds only: a stage heading each would put the answer past
	# the first 5,000 characters of the HTML (Starlight prints the list twice, ahead of the article).
	head = fm(lang, title, desc, caveat, aliases, sources(lang, story=bool(cid)))
	head = head[:-4] + 'tableOfContents:\n  maxHeadingLevel: 2\n---\n'
	return head + '\n'.join(body).rstrip('\n') + '\n'


# ---------------------------------------------------------------- index pages

INDEX_TITLES = {'bosses-story': 'bosses_story', 'bosses-story-2': 'bosses_story2', 'bosses-resource': 'bosses_res'}
# The main-story bosses take two index pages, by chapter: one list passes the first 5,000 characters.
STORY_SPLIT = {'bosses-story': range(101, 105), 'bosses-story-2': range(105, 115)}


def index_titles(key):
	if key in MODE_INDEX:
		return mode_titles(key)
	out = {lang: L[lang][INDEX_TITLES[key]] for lang in LANGS}
	out['zh-cn'] = SIMPLIFIED_TITLES[key]
	return out


def index_page(key, lang):
	t = lab(lang)
	c = client('cn')
	titles = index_titles(key)
	mode = MODE_INDEX.get(key)
	resource = key == 'bosses-resource'
	rows, n, n_gl = [], 0, 0
	for slug, p in bosses().items():
		kinds = where(p, lang)
		apps = p['apps']
		if mode:
			if mode not in kinds:
				continue
		else:
			# The story and resource indexes keep to those stages: the modes have their own.
			kinds = [k for k in kinds if k not in em.MODES]
			apps = [a for a in apps if not is_mode(a)]
			mine = [k for k in kinds if (k in RESOURCE if resource else k in STORY_SPLIT[key])]
			if not mine or (not resource and kinds[0] not in STORY_SPLIT[key]):
				continue
		n += 1
		n_gl += p['global']
		careers = list(dict.fromkeys(c.field(a['monster'], 'career') for a in apps))
		dmgs = list(dict.fromkeys(c.field(a['monster'], 'dmgType') for a in apps))
		name = boss_link(slug, lang) if p['page'] else t['mainland'].format(n=boss_names(p, 'zh-cn') if p['stem'] else g.clean(c.name(p['apps'][0]['monster'])))
		# A mode's index names the other places only: its own mode follows the table, under Stages.
		others = [k for k in kinds if k != mode]
		cells = [name, t['sep'].join(afflatus(x, lang) for x in careers), t['sep'].join(damage(d, lang) for d in dmgs),
			t['sep'].join(where_short(k, lang) for k in others) or '—']
		rows.append('| ' + ' | '.join(cells) + ' |')
	mainland_only = any(not p['global'] for p in bosses().values() if (mode in where(p, lang) if mode else where(p, lang)[0] in STORY_SPLIT.get(key, ())))
	if mode == 'manes':
		desc = t['desc_bmanes'].format(m=em.mode_name(mode, lang), n=n, g=n_gl)
		caveat = t['cav_story'] if mainland_only else t['cav_manes']
	elif mode == 'isle':
		desc = t['desc_bisle'].format(m=em.mode_name(mode, lang), n=n, t=len(em.isle()), mm=manifest(lang))
		caveat = t['cav_isle'].format(m=em.mode_name(mode, lang), mm=manifest(lang))
	elif resource:
		desc = t['desc_res'].format(n=n, k=len(RESOURCE))
		caveat = t['cav_res']
	else:
		codes = [chapter_code(k) for k in STORY_SPLIT[key]]
		desc = t['desc_story'].format(n=n, a=codes[0], b=codes[-1])
		caveat = t['cav_story'] if mainland_only else t['cav_story1']
	aliases = [titles[x] for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')]
	if mode:
		aliases += [em.mode_name(mode, x) for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')]
	cols = list(t['icols'][:3]) + [t['also']] if mode else t['icols']
	body = ['| ' + ' | '.join(cols) + ' |', '| --- | --- | --- | --- |'] + rows
	if mode:  # the stages of the mode, with every wave
		body += ['', f'## {t["stages"]}', '', f'- {where_short(mode, lang)}']
	srcs = sources(lang, story=not resource and not mode, modes=[mode] if mode else ())
	return fm(lang, titles[lang], desc, caveat, aliases, srcs) + '\n'.join(body) + '\n'


def manifest(lang):
	"""The game's word for a Myth Manifest."""
	return g.text(MANIFEST, 'zh-CN' if lang == 'zh-cn' else GLK[lang])


# ---------------------------------------------------------------- endgame mode pages

MODE_INDEX = {'bosses-manes': 'manes', 'bosses-isle': 'isle'}
# The bosses met only in Limbo and Lucidscape, which no other index lists: two pages per mode, split at
# the issue that halves them, as one list of about 50 passes the first 5,000 characters. A boss met in
# both is listed under Limbo.
WW_INDEX = {'bosses-limbo': ('limbo', 1), 'bosses-limbo-2': ('limbo', 2), 'bosses-lucidscape': ('lucid', 1), 'bosses-lucidscape-2': ('lucid', 2)}
MANIFEST = 'language_10061151'  # Myth Manifest


def mode_titles(page):
	"""{lang: title} of an endgame page: the boss indexes, the line-ups of Mane's Bulletin and Isle of
	Echoes, the issues of Limbo and Lucidscape and the indexes of the bosses met only there."""
	if page in WW_INDEX:
		mode, part = WW_INDEX[page]
		return {lang: lab_static(lang)['mbosses_n'].format(m=em.mode_name(mode, lang), r='I' * part) for lang in LANGS + ['zh-cn']}
	mode = MODE_INDEX.get(page) or next(m for m, slug in em.PAGE.items() if slug == page)
	kind = 'menemies' if page in ('manes-bulletin', 'isle-of-echoes') else 'missues' if mode in ('limbo', 'lucid') else 'mbosses'
	return {lang: lab_static(lang)[kind].format(m=em.mode_name(mode, lang)) for lang in LANGS + ['zh-cn']}


def lab_static(lang):
	"""lab() without the converter: zh-cn takes the Traditional template converted by a fixed map."""
	if lang != 'zh-cn':
		return L[lang]
	return {'menemies': '{m}敌人', 'mbosses': '{m}首领', 'missues': '{m}各期', 'mbosses_n': '{m}首领 {r}'}


def mode_head(lang, page, desc, caveat, modes, toc=2):
	titles = mode_titles(page)
	mode = modes[0]
	aliases = [titles[x] for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')] + [em.mode_name(mode, x) for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')]
	head = fm(lang, titles[lang], desc, caveat, aliases, sources(lang, story=False, modes=modes))
	tail = f'tableOfContents:\n  maxHeadingLevel: {toc}\n---\n' if toc else 'tableOfContents: false\n---\n'
	return head[:-4] + tail


def mode_apps(mode):
	return [a for a in appearances() if a['chapter'] == mode]


def boss_cell(mid, lang):
	"""A boss's name, linked to its page where it has one."""
	slug = boss_of(mid)
	return boss_link(slug, lang, mname(mid, lang)) if slug else mname(mid, lang)


def manes_page(lang):
	t = lab(lang)
	m = em.mode_name('manes', lang)
	apps = mode_apps('manes')
	body, groups = [], {}
	for tg in em.manes():
		if tg['global']:
			groups.setdefault(em.activity_name(tg['activity'], lang), []).append(tg)
	for head, tgs in groups.items():
		body += [f'## {head}', '']
		for tg in tgs:
			rows = [a for a in apps if a['episode'] == ('manes', tg['type'])]
			table, nc = wave_table(rows, lang)
			body += [f'### {mode_stage(rows[0]["stage"], lang)}', ''] + table + [''] + order_notes(tg['battle'], lang)
			if nc:
				body += [t['nocount'].format(info=word('info', lang)), '']
	cn_only = [tg for tg in em.manes() if not tg['global']]
	if cn_only:
		body += [f'## {t["mainland_head"]}', '', f'| {t["mcols"][0]} | {t["mcols"][1]} |', '| --- | --- |']
		for tg in cn_only:
			bs = [a['monster'] for a in apps if a['episode'] == ('manes', tg['type']) and a['boss']]
			body.append(f'| {tg["name"]} | {t["sep"].join(dict.fromkeys(mname(b, lang) for b in bs))} |')
	hps = sorted({client('cn').hp(a['monster'])[0] for a in apps if a['boss']})
	desc = t['desc_manes'].format(m=m, n=len(em.manes()), hp=t['hp_or'].join(num(int(h), lang) for h in hps))
	return mode_head(lang, 'manes-bulletin', desc, t['cav_manes'], ['manes']) + '\n'.join(body).rstrip('\n') + '\n'


def span(r, lang):
	t = lab(lang)
	if not r:
		return '—'
	_, a, b, _ = r
	return t['span'].format(a=a, b=b) if b else t['open'].format(a=a)


def isle_page(lang):
	t = lab(lang)
	m = em.mode_name('isle', lang)
	apps = mode_apps('isle')
	body = []
	for tw in em.isle():
		body += [f'## {gl_or_cn(tw["key"], tw["name"], lang)}', '', '| ' + ' | '.join(t['rcols']) + ' |', '| --- | --- | --- |']
		rounds = {key: {r[0]: r for r in rs} for key, rs in tw['rounds'].items()}
		for n in sorted(set(rounds['cn']) | set(rounds['gl'])):
			body.append(f'| {n} | {span(rounds["cn"].get(n), lang)} | {span(rounds["gl"].get(n), lang)} |')
		body.append('')
		for la in tw['layers']:
			rows = [a for a in apps if a['episode'] == ('isle', la['episode'])]
			head = mode_stage(rows[0]['stage'], lang)
			name = stage_name(la['episode'], lang) if lang == 'zh-cn' or la['global'] else client('cn').episode[la['episode']]['name']
			table, nc = wave_table(rows, lang)
			body += [f'### {head}' + (f' {name}' if name else ''), ''] + table + [''] + order_notes(la['battle'], lang)
			if nc:
				body += [t['nocount'].format(info=word('info', lang)), '']
	layers = [len(tw['layers']) for tw in em.isle()]
	per = t['hp_or'].join(str(x) for x in sorted(set(layers)))
	desc = t['desc_isle'].format(m=m, n=sum(layers), per=per, t=len(layers), mm=manifest(lang))
	caveat = t['cav_isle'].format(m=m, mm=manifest(lang))
	return mode_head(lang, 'isle-of-echoes', desc, caveat, ['isle']) + '\n'.join(body).rstrip('\n') + '\n'


def weekwalk_page(mode, lang):
	"""Limbo or Lucidscape: each issue's layers and battles, with the bosses of each battle."""
	t = lab(lang)
	c = client('cn')
	m = em.mode_name(mode, lang)
	issues = em.limbo() if mode == 'limbo' else em.lucid()
	apps = mode_apps(mode)
	body, names = [], set()
	for i in issues:
		head = t['issue'].format(n=i['issue']) + ('' if i['global'] else t['paren'].format(x=t['mainland_head']))
		body += [f'## {head}', '', '| ' + ' | '.join(t['lcols']) + ' |', '|' + ' --- |' * len(t['lcols'])]
		for la in i['layers']:
			for n, bid in la['battles']:
				bs = list(dict.fromkeys(a['monster'] for a in apps if a['episode'] == (mode, la['map'], n) and a['boss']))
				for mid in bs:
					names.add(name_key(mid))
					body.append(f'| {la["scene"]} | {n} | {boss_cell(mid, lang)} | {aff_cell(mid, lang)} | '
						f'{damage(c.field(mid, "dmgType"), lang)} | {level_text(c.monster[mid]["level"], lang)} | {hp_text(mid, lang)} |')
		body.append('')
	nums = [i['issue'] for i in issues]
	desc = t['desc_ww'].format(m=m, a=nums[0], b=nums[-1], n=sum(len(i['layers']) for i in issues), k=len(names))
	cn_only = [i['issue'] for i in issues if not i['global']]
	assert cn_only == list(range(cn_only[0], cn_only[-1] + 1)) and cn_only[-1] == nums[-1], f'{mode}: the mainland-only issues are not the last ones'
	caveat = t['cav_ww'].format(x=join_and(map(str, cn_only), lang) if lang == 'en' else t['sep'].join(map(str, cn_only)))
	return mode_head(lang, em.PAGE[mode], desc, caveat, [mode], toc=0) + '\n'.join(body).rstrip('\n') + '\n'


@functools.cache
def ww_parts():
	"""{index key: [(slug, first issue)]}: the bosses met only in Limbo and Lucidscape, by the mode they are
	listed under (Limbo where met in both) and the issue they are first met in there."""
	by_mode = {'limbo': [], 'lucid': []}
	for slug, p in bosses().items():
		if not p['page'] or not all(a['chapter'] in ('limbo', 'lucid') for a in p['apps']):
			continue
		mode = 'limbo' if any(a['chapter'] == 'limbo' for a in p['apps']) else 'lucid'
		first = min(a['stage']['issue']['issue'] for a in p['apps'] if a['chapter'] == mode)
		by_mode[mode].append((slug, first))
	out = {}
	for mode, rows in by_mode.items():
		rows.sort(key=lambda r: r[1])
		issues = sorted({r[1] for r in rows})
		# The last issue of the first part: the one that leaves the two parts nearest in size.
		cut = min(issues[:-1], key=lambda x: abs(2 * sum(r[1] <= x for r in rows) - len(rows)))
		keys = [k for k, (m, _) in WW_INDEX.items() if m == mode]
		out[keys[0]] = [r for r in rows if r[1] <= cut]
		out[keys[1]] = [r for r in rows if r[1] > cut]
	return out


def ww_index_page(key, lang):
	"""An index of bosses met only in Limbo and Lucidscape (WW_INDEX)."""
	t = lab(lang)
	c = client('cn')
	mode, _ = WW_INDEX[key]
	rows = ww_parts()[key]
	titles = mode_titles(key)
	body = ['| ' + ' | '.join(list(t['icols'][:3]) + [t['firstmet']]) + ' |', '| --- | --- | --- | --- |']
	for slug, first in rows:
		apps = bosses()[slug]['apps']
		careers = list(dict.fromkeys(c.field(a['monster'], 'career') for a in apps))
		dmgs = list(dict.fromkeys(c.field(a['monster'], 'dmgType') for a in apps))
		body.append('| ' + ' | '.join([boss_link(slug, lang), t['sep'].join(afflatus(x, lang) for x in careers),
			t['sep'].join(damage(d, lang) for d in dmgs), t['issue'].format(n=first)]) + ' |')
	body += ['', f'## {t["stages"]}', '', f'- {where_short(mode, lang)}']
	# Limbo's pages hold the bosses met in both modes too; Lucidscape's only those met there alone.
	only = t['both_ww'].format(l=em.mode_name('limbo', lang), u=em.mode_name('lucid', lang)) if mode == 'limbo' else em.mode_name(mode, lang)
	desc = t['desc_bww'].format(n=len(rows), only=only, m=em.mode_name(mode, lang), a=rows[0][1], b=rows[-1][1])
	aliases = [titles[x] for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')] + [em.mode_name(mode, x) for x in ('en', 'zh-tw', 'zh-cn', 'ja', 'ko')]
	srcs = sources(lang, story=False, modes=['limbo', 'lucid'])
	return fm(lang, titles[lang], desc, t['cav_bww'], aliases, srcs) + '\n'.join(body) + '\n'


# ---------------------------------------------------------------- writing

def pages(lang):
	"""{path under the language's docs folder: text} of every enemy page."""
	out = {}
	for key in INDEX_TITLES:
		out[f'enemies/{key}.md'] = index_page(key, lang)
	for cid in STORY:
		out[f'enemies/{lineup_slug(cid)}.md'] = lineup_page(cid, lang)
	out['enemies/resource-stages.md'] = lineup_page(0, lang)
	for key in MODE_INDEX:
		out[f'enemies/{key}.md'] = index_page(key, lang)
	out['enemies/manes-bulletin.md'] = manes_page(lang)
	out['enemies/isle-of-echoes.md'] = isle_page(lang)
	out['enemies/limbo.md'] = weekwalk_page('limbo', lang)
	out['enemies/lucidscape.md'] = weekwalk_page('lucid', lang)
	for key in WW_INDEX:
		out[f'enemies/{key}.md'] = ww_index_page(key, lang)
	for slug, p in bosses().items():
		if p['page']:
			out[f'enemies/bosses/{slug}.md'] = boss_page(slug, lang)
	return out


def write(lang):
	d = DOCS / (lab(lang)['dir'] if lang != 'en' else '')
	new = pages(lang)
	old = {p.relative_to(d).as_posix() for p in (d / 'enemies').rglob('*.md')} if (d / 'enemies').exists() else set()
	for rel in old - set(new):
		(d / rel).unlink()
	for rel, text_ in new.items():
		path = d / rel
		path.parent.mkdir(parents=True, exist_ok=True)
		if not path.exists() or path.read_text() != text_:
			path.write_text(text_)
	return len(new)


def write_zh_cn(conv):
	"""The zh-cn pages (scripts/to-zh-cn.py): labels converted from Traditional Chinese, names and game
	text from the mainland client."""
	global _CONV
	_CONV = conv
	return write('zh-cn')


def sidebar():
	"""The Enemies group's items (astro.config.mjs): the two boss indexes, then the line-up pages."""
	return ([f'enemies/{k}' for k in INDEX_TITLES] + [f'enemies/{lineup_slug(c)}' for c in STORY] + ['enemies/resource-stages']
		+ ['enemies/bosses-manes', 'enemies/manes-bulletin', 'enemies/bosses-isle', 'enemies/isle-of-echoes', 'enemies/limbo', 'enemies/lucidscape'])


def facts():
	"""{page: {part: value}}: what each enemy page rests on, for pipeline/upstream.py. Both clients'
	values are read, so a change in either shows; check_clients() reports where they part."""
	c = client('cn')
	gl = client('gl')
	out = collections.defaultdict(dict)

	def monster(mid):
		return {'level': c.monster[mid]['level'], 'hp': c.hp(mid), 'career': c.field(mid, 'career'), 'dmg': c.field(mid, 'dmgType'),
			'name': g.clean(c.name(mid)), 'en name': g.text(gl.name(mid), 'en') if mid in gl.monster else None,
			'passives': c.passives(mid), 'actives': c.actives(mid), 'ultimates': c.ultimates(mid)}

	def skills(mid):
		ids = list(c.passives(mid)) + [s for r in c.actives(mid) for s in r] + list(c.ultimates(mid))
		return {f'{key} {sid}': ((cl.skill_effect(sid) or {}).get('desc') if key == 'cn' else g.text((cl.skill_effect(sid) or {}).get('desc'), 'en'))
			for sid in ids for key, cl in (('cn', c), ('gl', gl))}

	for a in appearances():
		if is_mode(a):
			page = f'enemies/{em.PAGE[a["chapter"]]}'
		else:
			page = 'enemies/resource-stages' if a['place'][0] == 'resource' else None if a['chapter'] in MAINLAND else f'enemies/{lineup_slug(a["chapter"] % 100 + 100)}'
		key = f'{a["episode"]}{" first" if a["first"] else ""} wave {a["wave"]} {a["monster"]}'
		if page:
			out[page][key] = {**monster(a['monster']), 'count': a['count'], 'boss': a['boss']}
		slug = boss_of(a['monster']) if a['boss'] else None
		if slug:
			p = f'enemies/bosses/{slug}'
			out[p][key] = monster(a['monster'])
			out[p].update(skills(a['monster']))
			out[p][f'description {a["monster"]}'] = (g.clean(c.des(a['monster'])), g.text(gl.des(a['monster']), 'en') if a['monster'] in gl.monster else None)
	for slug, p in bosses().items():
		out['enemies/bosses-story'][slug] = (p['global'], [x for x in where(p, 'en')])
	# The modes: which targets, layers and issues the global client has, and the rounds of each tower.
	for t in em.manes():
		out['enemies/manes-bulletin'][f'target {t["type"]}'] = (t['name'], t['activities'], t['global'])
	for tw in em.isle():
		out['enemies/isle-of-echoes'][f'tower {tw["tower"]}'] = (tw['name'], tw['rounds'], [(la['index'], la['episode'], la['global']) for la in tw['layers']])
	for mode, issues in (('limbo', em.limbo()), ('lucid', em.lucid())):
		for i in issues:
			out[f'enemies/{em.PAGE[mode]}'][f'issue {i["issue"]}'] = (i['global'], [(la['scene'], la['battles']) for la in i['layers']])
	lua = ROOT / 'cache' / 'cn' / g.CN['commit'] / 'data' / 'lua' / 'modules' / 'logic' / 'character' / 'config' / 'CharacterDataConfig.lua'
	m = re.search(r'function CharacterDataConfig:getMonsterHp\(.*?\nend\n', lua.read_text(), flags=re.S) if lua.exists() else None
	out['enemies/bosses-story']['HP function (CharacterDataConfig:getMonsterHp)'] = m.group(0) if m else 'not found'
	return dict(out)


def main(argv):
	if argv[:1] == ['check']:
		check_hp()
		d = check_clients()
		for x in d:
			print(x)
		print(f'HP: {len(FANDOM_HP)} monsters agree with Fandom; clients: {len(d)} difference(s); '
			f'{sum(p["page"] for p in bosses().values())} boss pages, {sum(not p["global"] for p in bosses().values())} boss(es) in the mainland client only, '
			f'{sum(p["page"] and all(a["chapter"] in ("limbo", "lucid") for a in p["apps"]) for p in bosses().values())} of them met in Limbo or Lucidscape alone')
		return 1 if d else 0
	if argv[:1] == ['write']:
		check_hp()
		notes, d = client_notes()
		if d:
			for x in d:
				print(x)
			raise SystemExit(f'{len(d)} difference(s) between the clients: say on the pages what the global client has, then write')
		n = sum(write(lang) for lang in (argv[1:] or LANGS))
		print(f'{n} enemy pages written; HP agrees with Fandom for {len(FANDOM_HP)} monsters; the clients differ on the Afflatus of '
			f'{len(notes["career"])} monster(s) and the order of {len(notes["order"])} wave(s), which the pages state, and agree on every other field read')
		return 0
	print(__doc__)
	return 2


if __name__ == '__main__':
	sys.exit(main(sys.argv[1:]))
