"""The endgame modes whose bosses pipeline/enemies.py adds: Mane's Bulletin, Isle of Echoes, Limbo and Lucidscape.

  import enemy_modes as em
  em.stages()          every battle of the modes, in order: one dict per battle (see Stage)
  em.MODES             the modes, in the order of the pages

How the client reaches the battles (re1999-data at the pinned commits; the Lua files named are those read):
  Mane's Bulletin (activity128_*, BossRushConfig.lua, Activity128Config.lua, BossRushController.lua):
    activity128_stage rows of version 1 and 2 (version 0 is the old Mane's Bulletin) give each activity's
    three targets; `type` (101-118) is the target. activity128_episode (activityId, stage, layer) names its
    episode; episode.battleId the fight. A target keeps one line-up across activities (checked). The bosses
    in turn are the wave's bossId (BossRushController._respBeginFight: one HP bar per id), the same list
    activity128_countboss gives (checked).
  Isle of Echoes (tower_boss, tower_boss_episode, tower_boss_time, TowerConfig.lua, TowerEpisodeMo.lua):
    a tower per Myth Manifest; tower_boss.bossId is a row of tower_assist_boss, the ally the player levels
    up there, not an enemy. Each layer (tower_boss_episode) is one episode; layers with openRound > 0 are
    shown as SP-1, SP-2, ... (TowerEpisodeMo.getEpisodeIndex), the others by their place in the preLayerId
    chain. tower_boss_time gives each tower's rounds with dates, per client.
  Limbo (weekwalk type 3, weekwalk_scene, WeekwalkElementInfoMO.lua): a layer from 11 (EX-1) fights
    fightIdFront in its first battle and fightIdRear in its second. Issues 1-24 have no fight ids in
    weekwalk.json: their battles are elements (weekwalk_element) that the server names per layer, so
    they are not read.
  Lucidscape (weekwalk_ver2, weekwalk_ver2_scene, WeekWalk_2HeartResultView.lua): battle 1 is
    fightIdFront, battle 2 fightIdRear.
  No table gives the dates of a Mane's Bulletin activity or of a Limbo or Lucidscape issue (the server
  sends them: WeekwalkInfoMO.time), so the pages give none.
"""
import functools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gamedata as g  # noqa: E402

MODES = ['manes', 'isle', 'limbo', 'lucid']
# The game's name of each mode, as a language key of the global client.
NAME_KEY = {'manes': 'language_10000065', 'isle': 'language_10058588', 'limbo': 'language_10020492', 'lucid': 'language_10071629'}
PAGE = {'manes': 'manes-bulletin', 'isle': 'isle-of-echoes', 'limbo': 'limbo', 'lucid': 'lucidscape'}
TABLES = {
	'manes': 'activity.json, activity128_stage.json, activity128_episode.json, activity128_countboss.json',
	'isle': 'tower_boss.json, tower_boss_episode.json, tower_boss_time.json',
	'limbo': 'weekwalk.json, weekwalk_scene.json',
	'lucid': 'weekwalk_ver2.json, weekwalk_ver2_scene.json',
}
LUA = {
	'manes': ['modules/logic/bossrush/controller/BossRushController.lua', 'modules/logic/versionactivity1_4/act128/config/Activity128Config.lua'],
	'isle': ['modules/logic/tower/config/TowerConfig.lua', 'modules/logic/tower/model/TowerEpisodeMo.lua'],
	'limbo': ['modules/logic/weekwalk/model/WeekwalkElementInfoMO.lua'],
	'lucid': ['modules/logic/weekwalk_2/view/WeekWalk_2HeartResultView.lua'],
}


def _idx(rows, *keys):
	return {tuple(r[k] for k in keys) if len(keys) > 1 else r[keys[0]]: r for r in rows}


def mode_name(mode, lang):
	"""The mode's name in a page language (zh-cn: the global client's Simplified Chinese string)."""
	return g.text(NAME_KEY[mode], {'en': 'en', 'zh-tw': 'zh-TW', 'zh-cn': 'zh-CN', 'ja': 'ja', 'ko': 'ko'}[lang])


def _battle_of(f, eid):
	e = _idx(f('episode'), 'id').get(eid)
	return e and e['battleId']


@functools.cache
def manes():
	"""The targets of Mane's Bulletin, in the order of their type: [{type, name (cn), key (gl or None),
	battle, activities, activity (the first, whose name the mode shows), global}]."""
	out = {}
	gl_stage = {r['type']: r for r in g.gl('activity128_stage') if r['version'] in (1, 2)}
	stage = _idx([r for r in g.cn('activity128_stage') if r['version'] in (1, 2)], 'activityId', 'stage')
	for r in g.cn('activity128_episode'):
		s = stage.get((r['activityId'], r['stage']))
		if not s:
			continue
		bid = _battle_of(g.cn, r['episodeId'])
		t = out.setdefault(s['type'], {'type': s['type'], 'name': s['name'], 'key': gl_stage.get(s['type'], {}).get('name'),
			'battle': bid, 'episode': r['episodeId'], 'activities': [], 'global': s['type'] in gl_stage})
		t['activities'].append(r['activityId'])
		battle = _idx(g.cn('battle'), 'id')
		if battle[bid]['monsterGroupIds'] != battle[t['battle']]['monsterGroupIds']:
			raise SystemExit(f"Mane's Bulletin target {s['type']}: episode {r['episodeId']} has another line-up")
	count = _idx(g.cn('activity128_countboss'), 'battleId')
	group = _idx(g.cn('monster_group'), 'id')
	for t in out.values():
		t['activity'] = t['activities'][0]
		gids = [int(x) for x in _idx(g.cn('battle'), 'id')[t['battle']]['monsterGroupIds'].split('#')]
		bosses = [x for gid in gids for x in group[gid]['bossId'].split('#') if x]
		cb = count.get(t['battle'])
		if cb and cb['monsterId'].split('#') != bosses:
			raise SystemExit(f"Mane's Bulletin target {t['type']}: activity128_countboss {cb['monsterId']} is not the bossId {bosses}")
	return [out[k] for k in sorted(out)]


def activity_name(aid, lang):
	if lang == 'zh-cn' or not g.gl_row('activity', aid):
		return g.cn_row('activity', aid)['name']
	return g.gl_text('activity', aid, 'name', {'en': 'en', 'zh-tw': 'zh-TW', 'ja': 'ja', 'ko': 'ko'}[lang])


@functools.cache
def isle():
	"""The towers of Isle of Echoes: [{tower, name (cn), key (gl), rounds {cn: [...], gl: [...]}, layers: [...]}].
	A layer: {layer, index ('3' or 'SP-1'), episode, battle, openRound, global}."""
	gl_eps = {(r['towerId'], r['layerId']) for r in g.gl('tower_boss_episode')}
	gl_boss = _idx(g.gl('tower_boss'), 'towerId')
	out = []
	for t in g.cn('tower_boss'):
		rows = {r['layerId']: r for r in g.cn('tower_boss_episode') if r['towerId'] == t['towerId']}
		chain, cur = [], next(k for k, r in rows.items() if r['preLayerId'] == 0)
		nxt = {r['preLayerId']: k for k, r in rows.items()}
		while cur is not None:
			chain.append(cur)
			cur = nxt.get(cur)
		assert len(chain) == len(rows), f'tower {t["towerId"]}: the layers do not form one chain'
		normal = sum(1 for k in chain if rows[k]['openRound'] == 0)
		layers = []
		for i, k in enumerate(chain, 1):
			r = rows[k]
			sp = r['openRound'] > 0
			assert not sp or i > normal, f'tower {t["towerId"]}: an SP layer before a normal one'
			layers.append({'layer': k, 'index': f'SP-{i - normal}' if sp else str(i), 'episode': r['episodeId'],
				'battle': _battle_of(g.cn, r['episodeId']), 'openRound': r['openRound'], 'global': (t['towerId'], k) in gl_eps})
		rounds = {key: sorted(([r['round'], r['startTime'], r['endTime'], r['isPermanent']] for r in f('tower_boss_time') if r['towerId'] == t['towerId']))
			for key, f in (('cn', g.cn), ('gl', g.gl))}
		out.append({'tower': t['towerId'], 'name': t['name'], 'key': gl_boss.get(t['towerId'], {}).get('name'), 'rounds': rounds, 'layers': layers})
	return out


def _weekwalk(table, scene_table, where):
	"""Issues of Limbo or Lucidscape: [{issue, global, layers: [{map, layer, scene (EX-n), battles: [(1, id), (2, id)]}]}]."""
	scenes = _idx(g.cn(scene_table), 'id')
	gl_ids = {r['id'] for r in g.gl(table)}
	issues = {}
	for r in sorted(g.cn(table), key=lambda r: (r['issueId'], r['layer'])):
		if not where(r) or not (r['fightIdFront'] or r['fightIdRear']):
			continue
		i = issues.setdefault(r['issueId'], {'issue': r['issueId'], 'global': True, 'layers': []})
		i['global'] &= r['id'] in gl_ids
		i['layers'].append({'map': r['id'], 'layer': r['layer'], 'scene': scenes[r['sceneId']]['name'], 'global': r['id'] in gl_ids,
			'battles': [(n, b) for n, b in ((1, r['fightIdFront']), (2, r['fightIdRear'])) if b]})
	return [issues[k] for k in sorted(issues)]


@functools.cache
def limbo():
	return _weekwalk('weekwalk', 'weekwalk_scene', lambda r: r['type'] == 3)


@functools.cache
def lucid():
	return _weekwalk('weekwalk_ver2', 'weekwalk_ver2_scene', lambda r: True)


def stages():
	"""Every battle of the modes, in page order: {mode, key (unique), battle, global, and the mode's fields}."""
	out = []
	for t in manes():
		out.append({'mode': 'manes', 'key': ('manes', t['type']), 'battle': t['battle'], 'global': t['global'], 'target': t})
	for t in isle():
		for la in t['layers']:
			out.append({'mode': 'isle', 'key': ('isle', la['episode']), 'battle': la['battle'], 'global': la['global'], 'tower': t, 'layer': la})
	for mode, issues in (('limbo', limbo()), ('lucid', lucid())):
		for i in issues:
			for la in i['layers']:
				for n, b in la['battles']:
					out.append({'mode': mode, 'key': (mode, la['map'], n), 'battle': b, 'global': la['global'], 'issue': i, 'layer': la, 'half': n})
	return out


def check_clients():
	"""The mode tables read, compared between the clients for what both have: [(what, id, field, mainland, global)]."""
	diffs = []
	gl_stage = _idx([r for r in g.gl('activity128_stage') if r['version'] in (1, 2)], 'activityId', 'stage')
	for (a, s), r in _idx([r for r in g.cn('activity128_stage') if r['version'] in (1, 2)], 'activityId', 'stage').items():
		o = gl_stage.get((a, s))
		if o and (o['type'], o['version']) != (r['type'], r['version']):
			diffs.append(('activity128_stage', (a, s), 'type', r['type'], o['type']))
	gl_ep = _idx(g.gl('activity128_episode'), 'activityId', 'stage', 'layer')
	for k, r in _idx(g.cn('activity128_episode'), 'activityId', 'stage', 'layer').items():
		o = gl_ep.get(k)
		if o and o['episodeId'] != r['episodeId']:
			diffs.append(('activity128_episode', k, 'episodeId', r['episodeId'], o['episodeId']))
	gl_tower = _idx(g.gl('tower_boss_episode'), 'towerId', 'layerId')
	for k, r in _idx(g.cn('tower_boss_episode'), 'towerId', 'layerId').items():
		o = gl_tower.get(k)
		for f in ('preLayerId', 'openRound', 'episodeId'):
			if o and o[f] != r[f]:
				diffs.append(('tower_boss_episode', k, f, r[f], o[f]))
	for table, scene in (('weekwalk', 'weekwalk_scene'), ('weekwalk_ver2', 'weekwalk_ver2_scene')):
		gl_w = _idx(g.gl(table), 'id')
		gl_s = _idx(g.gl(scene), 'id')
		cn_s = _idx(g.cn(scene), 'id')
		for r in g.cn(table):
			o = gl_w.get(r['id'])
			if not o:
				continue
			for f in ('issueId', 'layer', 'fightIdFront', 'fightIdRear'):
				if o[f] != r[f]:
					diffs.append((table, r['id'], f, r[f], o[f]))
			a, b = cn_s[r['sceneId']]['name'], g.text(gl_s[o['sceneId']]['name'], 'en') if o['sceneId'] in gl_s else None
			if (r['fightIdFront'] or r['fightIdRear']) and a != b:
				diffs.append((scene, r['id'], 'name', a, b))
	for s in stages():
		if not s['global']:
			continue
		if s['mode'] == 'manes':
			b = _battle_of(g.gl, s['target']['episode'])
			if b != s['battle']:
				diffs.append(('episode', s['target']['episode'], 'battleId', s['battle'], b))
		if s['mode'] == 'isle':
			b = _battle_of(g.gl, s['layer']['episode'])
			if b != s['battle']:
				diffs.append(('episode', s['layer']['episode'], 'battleId', s['battle'], b))
	return diffs


def global_battles():
	"""The battles of the modes that the global client has (for enemies.check_clients)."""
	return [s['battle'] for s in stages() if s['global']]
