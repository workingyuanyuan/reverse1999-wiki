"""After pnpm build, run python3 -I tests/test_official_videos.py."""
import json
import re
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'pipeline'))
import official_videos as videos  # noqa: E402

RECORDS = json.loads((ROOT / 'records/official-videos.json').read_text())
CHARACTERS = {a['slug']: a for a in json.loads((ROOT / 'records/arcanists.json').read_text())['arcanists']}
SHOW = 'dtoDLXZnzJE'
EXPECTED = {
	'regulus': ['bw5b7aEf11Y', 'sD5AkVfoOcQ', 'C94Dpi23q-o', 'zDgSEvOk71w', SHOW],
	'sonetto': ['e4qgG8IJ_dM', 'XxCNsmgG3Xw', SHOW],
	'apple': [],
}


class OfficialVideos(unittest.TestCase):
	def test_six_individual_uploads(self):
		individual = [v for v in RECORDS['videos'] if v['kind'] != 'show']
		pages = videos.by_character(dict(RECORDS, videos=individual), CHARACTERS)
		for slug, ids in EXPECTED.items():
			row, _ = videos.render(pages.get(slug), 'zh-tw')
			self.assertEqual(re.findall(r'watch\?v=([^)]+)', row), ids[:-1])
		row, _ = videos.render(pages['regulus'], 'zh-tw')
		self.assertIn('[人物 PV（繁中區）]', row)
		self.assertIn('[人物 PV（日區）]', row)
		self.assertIn('[聲演訪談（日區）]', row)

	def test_multiple_sources_one_link(self):
		first = RECORDS['videos'][0]
		second = dict(first, sources=['trailers'])
		pages = videos.by_character(dict(RECORDS, videos=[first, second]), CHARACTERS)
		row, sources = videos.render(pages['regulus'], 'en')
		self.assertEqual(row.count(first['id']), 1)
		self.assertEqual(sources.count('url: '), 2)

	def test_bad_records_identify_upload(self):
		first = RECORDS['videos'][0]
		for change in [dict(sources=[]), dict(sources=['missing']), dict(characters=['missing']),
				dict(kind='interview'), dict(id=first['id'] + '&t=12')]:
			with self.subTest(change=change), self.assertRaisesRegex(ValueError, first['id']):
				videos.by_character(dict(RECORDS, videos=[first, dict(first, **change)]), CHARACTERS)

	def test_rewrite_and_removal(self):
		pages = videos.by_character(RECORDS, CHARACTERS)
		for lang in videos.LABELS:
			for slug in EXPECTED:
				path = ROOT / 'src/content/docs' / ('' if lang == 'en' else lang) / 'arcanists' / f'{slug}.md'
				current = path.read_text()
				without = videos.update(current, None, lang)
				self.assertNotIn(videos.LABELS[lang]['title'], without)
				self.assertEqual(videos.update(without, pages.get(slug), lang), current)
				self.assertEqual(videos.update(current, pages.get(slug), lang), current)

	def test_built_first_tables(self):
		for lang, title, status, cast in [
			('', 'Official videos', 'Playback not tested', 'Joint cast program (Japan)'),
			('zh-tw', '官方影片', '播放未核', '聲優共演節目（日區）'),
			('zh-cn', '官方影片', '播放未核', '声优共演节目（日区）'),
			('ja', '公式動画', '再生テスト未実施', '声優共演番組（日本）'),
			('ko', '공식 영상', '재생 미확인', '성우 공동 출연 방송 (일본)'),
		]:
			for slug, ids in EXPECTED.items():
				with self.subTest(lang=lang, slug=slug):
					path = ROOT / 'dist' / lang / 'arcanists' / slug
					html = (path / 'index.html').read_text()
					md = path.with_suffix('.md').read_text()
					table = re.search(r'<table\b.*?</table>', html, re.S)[0]
					lines = re.search(r'(^\|.*\n)+', md, re.M)[0]
					urls = ['https://www.youtube.com/watch?v=' + vid for vid in ids]
					for text in [table, lines]:
						self.assertEqual(text.count(title), int(bool(ids)))
						self.assertEqual(re.findall(r'https://www\.youtube\.com/[^")\s]+', text), urls)
						if ids:
							self.assertIn(status, text)
							self.assertIn(cast, text)
					self.assertNotRegex(html, r'<(?:iframe|video)\b')
					if ids:
						self.assertEqual(re.findall(r'<a [^>]*href="https://www.youtube.com/[^>]*>([^<]+)</a>', table),
							re.findall(r'\[([^]]+)\]\(https://www.youtube.com/', lines))
						for source in RECORDS['sources'].values():
							if slug == 'sonetto' and '000000013.' in source['url']:
								continue
							self.assertIn(source['url'], html)
							self.assertIn(source['url'], md)


if __name__ == '__main__':
	unittest.main()
