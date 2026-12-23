"""Compare the game data the pages were written from with the current game data. Changes no page.

  python3 -I pipeline/upstream.py        (pnpm upstream)

The pages rest on two repositories of decoded client tables, pinned in records/sources.json.
This script reads the current head of each, fetches the same tables at that head into cache/,
and compares, page by page, the facts each page rests on:

  arcanists/<slug>   the arcanist's record (rarity, Afflatus, damage type, whether the global
                     client has it, Euphoria, Insight materials, base stats by level and Insight) and the game's text of the kit
                     in every language the clients carry
  index              which arcanists are out only on the mainland service
  systems/summoning  the summon rule texts of every banner type, in the mainland client and in
                     the global client's English text, and the base rates and pity of every pool
  psychubes/<slug>   the Psychube's record: rarity, tags, stats at max level, extra stat, the game's
                     recommendations, names and effect text in every language (pipeline/psychube.py)
  systems/statuses   the text of every status the page describes (records/statuses.json), both clients
  systems/insight    level caps and Sharpodonty cost of each Insight by rarity
  systems/combat     the Field Manual tips, the stat names and the Moxie cost of every Ultimate
  systems/controls   the default keys of both clients, the battle tutorial's text on cards, AP, Moxie and
                     merging, and the stages that open Auto Combat, Replay and battle speed
  systems/resonance  levels, grid, main Idea, materials, Resonance Patterns and their costs by rarity,
                     and each arcanist's set (pipeline/write_systems.py resonance_data)
  systems/materials  each material's kind, rarity, recipe, the stages that drop it with their labels and
                     its other sources; whether the two clients still agree (pipeline/materials.py)
  systems/resource-stages  each resource stage's cost, drops, free-clear and first-clear rewards, and the
                     Insight stages of each Afflatus
  enemies/<page>     each stage's waves (enemies, count, level, HP, Afflatus, damage), each boss's stages,
                     skills, skill text and description in both clients, which bosses the global client
                     has, the client's HP function, and whether the two clients still agree (pipeline/enemies.py);
                     for the endgame modes (pipeline/enemy_modes.py) also the targets of Mane's Bulletin,
                     the layers and round dates of each Isle of Echoes tower, and the issues of Limbo and
                     Lucidscape with the global client's share of each
  garments/<page>    each garment's route, arcanist and name in both clients, its sale rows (price, window,
                     shop), the gallery's collections, sets and Coming Soon garments, and the mainland-only
                     garments (pipeline/garments.py); check() failing (a count or a placement changed)
  community/         a new arcanist in the mainland client: its version's guides are looked for
  story/             the Story Compendium's commit (records/story.json): a newer commit that changes the
                     reading text is a note

Report: one line per difference, naming the page; lines starting "note" do not fail the check
(a new client build, a newer revision of a cited wiki page).
Exit 0: no difference. 1: differences. 2: the comparison could not be made.
A line whose first two fields (`page: detail`, or `kind: id` where a line has a third) are a key of
upstream/held.json is printed as `held: <line> — <reason>` and does not count as a difference.
There is no manifest and no --write: the pins in records/sources.json are the record.
upstream/README.md says how to update the pages after a difference.
"""
import json
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'pipeline'))
import build_records as br  # noqa: E402
import fetch_data  # noqa: E402

PINNED = json.loads((ROOT / 'records' / 'sources.json').read_text())
DOCS = ROOT / 'src' / 'content' / 'docs'
HELD = ROOT / 'upstream' / 'held.json'


def key_of(line):
	"""The key a line is held by: its first two fields."""
	return ': '.join(line.split(': ')[:2])


def head(repo):
	out = subprocess.run(['git', 'ls-remote', f'https://github.com/{repo}', 'refs/heads/main'],
		capture_output=True, text=True, timeout=60, check=True)
	return out.stdout.split()[0]


def table(pins, key, name):
	return json.loads((ROOT / 'cache' / key / pins[key]['commit'] / 'data' / 'json' / f'{name}.json').read_text())


def facts(pins):
	"""Everything the pages rest on, for one pair of commits."""
	br.PINS = pins
	cn = br.Side('cn', lambda s: s)
	maps = {lang: br.lang_map(code) for lang, code in br.LANGS.items()}
	gls = {lang: br.Side('gl', lambda s, m=m: m.get(s, s)) for lang, m in maps.items()}
	items = br.Items(maps)
	out = {'arcanists': {}, 'mainland-only': {}, 'summoning': {}}
	# Base stats (the Stats section, pipeline/scaffold.py stats): each level row, and each Insight's bonus.
	stat_rows = {}
	for r in table(pins, 'cn', 'character_level'):
		stat_rows.setdefault(r['heroId'], []).append([r[k] for k in ('level', 'hp', 'atk', 'def', 'mdef', 'technic')])
	for hid, c in sorted(cn.char.items()):
		if c['heroType'] == 0:
			continue
		in_gl = hid in gls['en'].char
		slug = br.SLUG_OVERRIDES.get(hid) or br.slug_of(br.plain(c['nameEng']))
		ranks = sorted(cn.rank.get(hid, []), key=lambda r: r['rank'])
		rec = {
			'record': {'stars': c['rare'] + 1, 'afflatus': c['career'], 'damage': c['dmgType'], 'inGlobal': in_gl,
				'euphoria': hid in cn.destiny, 'insight': [br.insight_step(r, items) for r in ranks if r['rank'] > 1],
				'stats': [sorted(stat_rows.get(hid, [])), [[e for e in (r['effect'] or '').split('|') if e.startswith(('1#', '4#'))] for r in ranks]]},
			'zh-CN': cn.kit(hid),
		}
		rec['record']['names'] = br.global_names(c, gls)
		if in_gl:
			for lang, side in gls.items():
				rec[lang] = side.kit(hid)
		out['arcanists'][slug] = rec
		if not in_gl:
			out['mainland-only'][slug] = br.plain(c['name'])
	# Summon rules: the text of every banner type (const.json, referenced from summon_pool_detail)
	# and the rates and pity of every pool.
	en = maps['en']
	for key in ('cn', 'gl'):
		const = {str(r['id']): r for r in table(pins, key, 'const')}
		for d in table(pins, key, 'summon_pool_detail'):
			info = d['info'].strip()
			text = const.get(info, {}).get('value2', '')
			if key == 'gl':
				text = en.get(text, text)
			# Markup and line breaks change with the layout of the in-game window, not with the rule.
			out['summoning'][f'{key} banner type {d["id"]}'] = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', text)).strip()
		out['summoning'][f'{key} rates and pity'] = sorted({(p['initWeight'], p['awardTime']) for p in table(pins, key, 'summon_pool')})
	out.update(system_facts(pins))
	return out


def system_facts(pins):
	"""What the Psychube pages and the newer system pages rest on, read through pipeline/gamedata.py."""
	import importlib
	import gamedata
	gamedata.use(pins)
	import psychube
	import write_systems
	psychube = importlib.reload(psychube)
	out = {'psychubes': {slug: {k: v for k, v in p.items() if k != 'slug'} for slug, p in psychube.REC.items()}}
	st = json.loads((ROOT / 'records' / 'statuses.json').read_text())
	ids = [r['id'] for sec in st['sections'] for r in sec['rows']]
	out['statuses'] = {f'{key} {i}': ((gamedata.cn_row if key == 'cn' else gamedata.gl_row)('skill_eff_desc', i) or {}).get('desc')
		for key in ('cn', 'gl') for i in ids}
	for i in ids:
		row = gamedata.gl_row('skill_eff_desc', i)
		out['statuses'][f'en {i}'] = gamedata.text(row['desc'], 'en') if row else None
	out['insight'] = {str(k): v for k, v in write_systems.insight_data().items()}
	out['combat'] = {
		'cn tips': [r['content'] for r in gamedata.cn('loading_text')],
		'en tips': [gamedata.text(r['content'], 'en') for r in gamedata.gl('loading_text')],
		'stats': [(r['id'], r['name']) for r in gamedata.cn('character_attribute')],
		'ultimate cost': sorted(str(c['uniqueSkill_point']) for c in gamedata.cn('character')),
	}
	out['controls'] = {f'{key} default keys': sorted((r['hud'], r['id'], r['key'], r['editable']) for r in read('key_binding'))
		for key, read in (('cn', gamedata.cn), ('gl', gamedata.gl))}
	out['controls']['fixed keys'] = sorted((r['hud'], tuple(r['blockkey'])) for r in gamedata.gl('key_block'))
	# HP and status rows of the tutorial are not on the page: 2 Moxie, 5 cards, 6 the action area, 8 merging, 9 Afflatus, 20 losing Moxie.
	out['controls']['tutorial'] = [(r['id'], gamedata.text(r['content1'], 'en')) for r in gamedata.gl('fight_technique') if r['id'] in (2, 5, 6, 8, 9, 20)]
	out['controls']['unlocks'] = sorted((r['id'], r['episodeId']) for r in gamedata.gl('open') if r['id'] in (20, 21, 35))
	import materials
	for page, read in (('materials', lambda: {str(r['id']): {k: v for k, v in r.items() if k != 'id'} for r in materials.materials_data(codes={})}),
			('resource-stages', lambda: {**{str(c): rows for c, rows in materials.resource_data().items()}, 'afflatus': materials.afflatus_stages()})):
		try:
			out[page] = read()
		except (AssertionError, KeyError, ValueError) as e:  # the data no longer fits what the page assumes
			out[page] = {'cannot be written': repr(e)}
	try:
		materials.check_clients()
	except AssertionError as e:  # the pages give one value where the clients now differ
		out['materials']['clients differ'] = out['resource-stages']['clients differ'] = str(e)
	import enemy_modes
	import enemies
	importlib.reload(enemy_modes)  # the mode tables are cached per pin too
	enemies = importlib.reload(enemies)  # its tables are cached per pin
	try:
		out['enemies'] = enemies.facts()
		d = enemies.check_clients()
		if d:
			out['enemies'].setdefault('enemies/bosses-story', {})['clients differ'] = d
	except (AssertionError, KeyError, ValueError, SystemExit) as e:  # the data no longer fits what the pages assume
		out['enemies'] = {'enemies/bosses-story': {'cannot be written': repr(e)}}
	import garments
	garments = importlib.reload(garments)  # its tables are cached per pin
	try:
		out['garments'] = garments.facts()
		errors = garments.check()
		if errors:
			out['garments'].setdefault('garments/index', {})['check fails'] = errors
	except (AssertionError, KeyError, ValueError, SystemExit) as e:  # the data no longer fits what the pages assume
		out['garments'] = {'garments/index': {'cannot be written': repr(e)}}
	try:
		r = write_systems.resonance_data()
		out['resonance'] = {
			**{f'{k[0]} stars {k[1]}': v for k, v in r['d'].items()},
			'grid': r['grid'], 'patterns open at': r['opens'],
			**{f'set {m}': sorted(a['slug'] for a in v) for m, v in r['sets'].items()},
			**{f'pattern {m}/{sid}': p for (m, sid), p in r['pats'].items()}}
	except SystemExit as e:  # the values no longer agree within a rarity: the page cannot be written as it is
		out['resonance'] = {'cannot be written': str(e)}
	gamedata.use(PINNED)
	return out


def diff_parts(a, b):
	return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))


def fandom_notes():
	"""Cited Fandom revisions that are no longer the latest: notes, since Fandom is a second witness."""
	notes = []
	for page in sorted(DOCS.glob('arcanists/*.md')) + [DOCS / 'systems' / f'{p}.md' for p in ('summoning', 'combat', 'insight')]:
		for title, oldid in re.findall(r'fandom\.com/wiki/([^?\s]+)\?oldid=(\d+)', page.read_text()):
			q = urllib.parse.urlencode({'action': 'query', 'prop': 'revisions', 'titles': urllib.parse.unquote(title),
				'rvprop': 'ids', 'format': 'json'})
			req = urllib.request.Request(f'https://reverse1999.fandom.com/api.php?{q}', headers={'User-Agent': 'Mozilla/5.0'})
			with urllib.request.urlopen(req, timeout=60) as r:
				pages = json.load(r)['query']['pages']
			rev = next(iter(pages.values()))['revisions'][0]['revid']
			if str(rev) != oldid:
				notes.append(f'note {page.relative_to(DOCS).with_suffix("")}: Fandom {urllib.parse.unquote(title)} has revision {rev}; the page cites {oldid}')
	# The art (records/art.json and records/art-psychubes.json, written by pipeline/fetch_art.py):
	# a newer upload of the file, and a Psychube file that was missing and is now there.
	def image_url(file):
		q = urllib.parse.urlencode({'action': 'query', 'titles': file, 'prop': 'imageinfo', 'iiprop': 'url', 'format': 'json'})
		req = urllib.request.Request(f'https://reverse1999.fandom.com/api.php?{q}', headers={'User-Agent': 'Mozilla/5.0'})
		with urllib.request.urlopen(req, timeout=60) as r:
			page = next(iter(json.load(r)['query']['pages'].values()))
		return (page.get('imageinfo') or [{}])[0].get('url')
	for section, record in (('arcanists', 'art.json'), ('psychubes', 'art-psychubes.json')):
		path = ROOT / 'records' / record
		art = json.loads(path.read_text()) if path.exists() else {}
		for slug, a in sorted(art.items()):
			url = image_url(a['file'])
			if url != a['url']:
				now = 'is gone' if not url else 'has a newer upload'
				notes.append(f'note {section}/{slug}: Fandom {a["file"]} {now}; the page shows the upload of {a["uploaded"]}')
		if section == 'psychubes':
			for p in json.loads((ROOT / 'records' / 'psychubes.json').read_text())['psychubes']:
				if p['slug'] not in art and image_url(f'File:{p["en"]} Psychube.png'):
					notes.append(f'note psychubes/{p["slug"]}: Fandom now has File:{p["en"]} Psychube.png; the page has no art')
	return notes


def story_notes():
	"""The Story Compendium (records/story.json) behind the story pages: a newer commit that changes its
	reading text is a note, since the Compendium revises and adds text often."""
	pin = json.loads((ROOT / 'records' / 'story.json').read_text())
	sha = head(pin['repo'])
	if sha == pin['commit']:
		return []
	# The trees of the reading folder at both commits, not the compare API: compare lists at most 300
	# files, and a release changes more. gh needs GH_TOKEN in CI (.github/workflows/upstream.yml).
	def blobs(commit):
		out = subprocess.run(['gh', 'api', f'repos/{pin["repo"]}/git/trees/{commit}:readable/story_reader_linked?recursive=1'],
			capture_output=True, text=True, timeout=120, check=True).stdout
		tree = json.loads(out)
		if tree['truncated']:
			raise RuntimeError(f'the tree of {pin["repo"]} at {commit[:7]} is truncated')
		return {t['path']: t['sha'] for t in tree['tree'] if t['type'] == 'blob'}
	old, new = blobs(pin['commit']), blobs(sha)
	changed = [f for f in old.keys() | new.keys() if old.get(f) != new.get(f)]
	if not changed:
		return []
	return [f'note story: the Story Compendium has commit {sha[:7]} after {pin["commit"][:7]}, {len(changed)} reading file(s) changed']


def main():
	try:
		current = {}
		for key, pin in PINNED.items():
			sha = head(pin['repo'])
			current[key] = {**pin, 'commit': sha}
			if fetch_data.fetch(key, sha, quiet=True) or fetch_data.fetch(key, pin['commit'], quiet=True):
				raise RuntimeError(f'could not fetch the tables of {key}')
			current[key]['build'] = json.loads(fetch_data.path_of(key, sha, 'data/meta.json').read_text())['version']
		lines = [f'note: {k} client {PINNED[k]["build"]} -> {current[k]["build"]} (commit {current[k]["commit"][:7]})'
			for k in PINNED if current[k]['commit'] != PINNED[k]['commit']]
		if lines:
			old, new = facts(PINNED), facts(current)
			pages = {p.stem for p in DOCS.glob('arcanists/*.md')}
			for slug in sorted(pages):
				a, b = old['arcanists'].get(slug, {}), new['arcanists'].get(slug, {})
				parts = diff_parts(a, b)
				if parts:
					lines.append(f'arcanists/{slug}: changed in {", ".join(parts)}')
			# The indexes use localized names even for arcanists without their own page.
			for slug in sorted((old['mainland-only'].keys() & new['mainland-only'].keys()) - pages):
				if old['arcanists'][slug]['record']['names'] != new['arcanists'][slug]['record']['names']:
					lines.append(f'index.md: {slug} global name changed')
			for slug in diff_parts(old['mainland-only'], new['mainland-only']):
				what = 'now in the global client' if slug in old['mainland-only'] else 'new, mainland client only'
				lines.append(f'index: {slug} ({new["mainland-only"].get(slug) or old["mainland-only"][slug]}) {what}')
			for slug in sorted(set(new['arcanists']) - set(old['arcanists']) - set(new['mainland-only'])):
				lines.append(f'note: new arcanist {slug} in both clients')
			# The community section holds a guide per arcanist (../COMMUNITY.md): a new arcanist on the
			# mainland client is a new game version, whose guides are looked for.
			for slug in sorted(set(new['arcanists']) - set(old['arcanists'])):
				lines.append(f'community: new arcanist {slug}; look for guides of the new version (community/, ../COMMUNITY.md)')
			for part in diff_parts(old['summoning'], new['summoning']):
				lines.append(f'systems/summoning: {part} changed')
			for slug in diff_parts(old['psychubes'], new['psychubes']):
				if slug not in old['psychubes']:
					lines.append(f'psychubes: new Psychube {slug}')
				elif slug not in new['psychubes']:
					lines.append(f'psychubes/{slug}: gone from the mainland client')
				else:
					lines.append(f'psychubes/{slug}: changed in {", ".join(diff_parts(old["psychubes"][slug], new["psychubes"][slug]))}')
			for page in ('statuses', 'insight', 'combat', 'controls', 'resonance', 'materials', 'resource-stages'):
				for part in diff_parts(old[page], new[page]):
					lines.append(f'systems/{page}: {part} changed')
			for page in diff_parts(old['garments'], new['garments']):
				parts = diff_parts(old['garments'].get(page, {}), new['garments'].get(page, {}))
				lines.append(f'{page}: changed in {", ".join(parts[:8])}{" …" if len(parts) > 8 else ""}')
			for page in diff_parts(old['enemies'], new['enemies']):
				parts = diff_parts(old['enemies'].get(page, {}), new['enemies'].get(page, {}))
				lines.append(f'{page}: changed in {", ".join(parts[:8])}{" …" if len(parts) > 8 else ""}')
		lines += fandom_notes()
		lines += story_notes()
	except Exception as e:  # noqa: BLE001
		print(f'comparison failed: {e}', file=sys.stderr)
		return 2
	held = json.loads(HELD.read_text(encoding='utf-8')) if HELD.exists() else {}
	differences = [l for l in lines if not l.startswith('note') and key_of(l) not in held]
	holding = [l for l in lines if not l.startswith('note') and key_of(l) in held]
	notes = [l for l in lines if l.startswith('note')]
	notes += [f'note: held, not reported: {key}' for key in held if not any(key_of(l) == key for l in holding)]
	for line in differences:
		print(line)
	for line in holding:
		print(f'held: {line} — {held[key_of(line)]}')
	for line in notes:
		print(line)
	print(f'{len(differences)} difference(s), {len(notes)} note(s), {len(holding)} held')
	return 1 if differences else 0


if __name__ == '__main__':
	sys.exit(main())
