// node --test tests/community-reader.test.mjs
import assert from 'node:assert/strict';
import { execFileSync } from 'node:child_process';
import { copyFileSync, globSync, mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import test from 'node:test';
import { Readability } from '@mozilla/readability';
import { JSDOM } from 'jsdom';
import { markdownToHtml } from 'satteri';
import { parse } from 'yaml';
import { pageMarkdown } from '../src/lib/page-md.mjs';
import { SITE, mdPath } from '../src/lib/site.mjs';

test('the Japanese guide index stays readable with 108 videos and two mirrors', (t) => {
	const root = mkdtempSync(join(tmpdir(), 'guide-index-'));
	t.after(() => rmSync(root, { recursive: true, force: true }));
	// Run the page writer with isolated records and output, including its sidebar.
	for (const dir of ['pipeline', 'records/community', 'src/content/docs/psychubes']) mkdirSync(join(root, dir), { recursive: true });
	// Include the writer's local imports and their records, never records/community/.
	for (const file of globSync(['pipeline/*.py', 'records/*.json'], { cwd: new URL('../', import.meta.url) })) {
		copyFileSync(new URL('../' + file, import.meta.url), join(root, file));
	}
	const sources = [], claims = [];
	for (let i = 0; i < 108; i++) {
		const id = 'fixture-' + i;
		const title = '【合成攻略】解析角色技能與配隊，介紹陣容選擇與關卡流程。' + i;
		const published = '2026-12-10';
		sources.push({
			id, title, published, read: published, creator: 'テスト', platform: 'Bilibili', server: 'cn', version: '4.2',
			subject: i % 2 ? 'evelyn' : 'aisling', url: 'https://example.org/video/' + i,
			mirror: i < 2 ? { title, published, platform: 'YouTube', url: 'https://example.org/watch?v=' + i } : undefined,
		});
		claims.push({ source: id, at: 1, kind: 'tip', topic: 'role', text: { en: 'Test', 'zh-tw': '測試', ja: 'テスト', ko: '테스트' } });
	}
	for (const [key, rows] of Object.entries({ sources, claims })) {
		writeFileSync(join(root, 'records/community', key + '.json'), JSON.stringify({ [key]: rows }));
	}
	execFileSync('python3', ['-I', 'pipeline/build_community.py'], { cwd: root });

	const id = 'ja/community';
	const [, front, body] = readFileSync(join(root, 'src/content/docs', id, 'index.md'), 'utf8').split(/^---\n/m);
	const data = parse(front);
	const twin = pageMarkdown({ id, data, body }, new Set([id]));
	// Match MarkdownContent.astro: the linked source notes also affect Readability's score.
	const dom = new JSDOM(`<main><div class="sl-markdown-content">
		<p class="not-content agent-note">${data.appliesTo} ${data.caveat} ${SITE}${mdPath(id)}</p>
		<p class="not-content answer">${data.description}</p>
		${markdownToHtml(body, { features: { gfm: true } }).html}
		<dl class="not-content facts"><dd><ul>${data.sources.map(s => `<li><a href="${s.url}">${s.title}</a></li>`).join('')}</ul></dd></dl>
	</div></main>`, { url: SITE + '/' + id + '/' });
	t.after(() => dom.window.close());
	const article = new Readability(dom.window.document).parse();
	assert.ok(article?.textContent.includes(data.description), 'lost the answer');
	assert.ok(article.textContent.includes(SITE + mdPath(id)), 'lost the Markdown pointer');
	const kept = JSDOM.fragment(article.content);
	assert.deepEqual([...kept.querySelectorAll('h2')].map(h => h.textContent), [...body.matchAll(/^## (.+)$/gm)].map(m => m[1]));
	assert.equal(kept.querySelectorAll('tbody tr').length, sources.length);
	// Compare the rows, not just the repeated links in the notes or twin header.
	const urls = data.sources.map(s => s.url);
	assert.equal(urls.length, sources.length + 2);
	assert.deepEqual([...kept.querySelectorAll('td:nth-child(2) a')].map(a => a.href), urls);
	const twinBody = twin.split('\n---\n')[1];
	assert.deepEqual([...twinBody.matchAll(/\]\((https:\/\/example\.org\/[^)]+)\)/g)].map(m => m[1]), urls);
	for (const s of sources.slice(0, 2)) {
		const guide = readFileSync(join(root, 'src/content/docs', id, s.subject + '.md'), 'utf8');
		assert.ok(guide.includes(s.url) && guide.split('\n---\n')[1].includes(s.mirror.url));
	}
});
