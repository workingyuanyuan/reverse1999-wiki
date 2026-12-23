// @ts-check
import { defineConfig } from 'astro/config';
import starlight from '@astrojs/starlight';
import sitemap from '@astrojs/sitemap';
import starlightLinksValidator from 'starlight-links-validator';
import { sitemapOptions } from './src/lib/sitemap.mjs';
import { ORIGIN, BASE, TITLE, DESCRIPTION } from './src/lib/site.mjs';
import { satteri } from '@astrojs/markdown-satteri';
import { hastBase, hastFootnotes } from './src/lib/hast-base.mjs';
import { arcanistSidebar, psychubeSidebar, storySidebar, communitySidebar } from './src/lib/sidebar.mjs';
import { anchorLabel } from './src/lib/anchor-label.mjs';

export default defineConfig({
	site: ORIGIN,
	base: BASE || undefined,
	trailingSlash: 'always',
	// Content links are written without the sub-path; this adds it in the HTML.
	// Straight quotes stay straight: the game's text is shown as it gives it (STACK.md).
	markdown: { processor: satteri({ hastPlugins: [hastBase, hastFootnotes] }), smartypants: false },
	integrations: [
		// Added here so that it takes options; Starlight then leaves its own copy out.
		sitemap(sitemapOptions()),
		starlight({
			title: TITLE,
			description: DESCRIPTION,
			defaultLocale: 'root',
			locales: {
				root: { label: 'English', lang: 'en' },
				'zh-tw': { label: '繁體中文', lang: 'zh-TW' },
				'zh-cn': { label: '简体中文', lang: 'zh-CN' },
				ja: { label: '日本語', lang: 'ja' },
				ko: { label: '한국어', lang: 'ko' },
			},
			// Left out of the site search: the agent note and the page notes, which repeat on every page
			// (the other names stay in), and a story stage's game text after its facts table, which was
			// about three quarters of the index; the whole site must stay under GitHub Pages' 1 GB. The
			// stage's title, table and headings are still searched. Selectors, not attributes on each
			// paragraph, which would add about 20 MB of HTML.
			pagefind: {
				index: {
					excludeSelectors: [
						'.agent-note',
						'.facts > dt',
						'.facts > dd:not([translate])',
						'.story-text > p',
						'.story-text > ul',
						'.story-text > ol',
						'.story-text > blockquote',
						'.story-text > details',
					],
				},
			},
			sidebar: [
				{
					label: 'Arcanists',
					translations: { 'zh-TW': '神秘學家', 'zh-CN': '神秘学家', ja: 'キャラクター', ko: '캐릭터' },
					// The Afflatus groups, then the Garments overview (pipeline/garments.py), which links its four pages.
					items: [...arcanistSidebar(), { slug: 'garments' }],
				},
				{
					label: 'Psychubes',
					translations: { 'zh-TW': '心相', 'zh-CN': '心相', ja: '心相', ko: '의지' },
					items: psychubeSidebar(),
				},
				{
					label: 'Systems',
					translations: { 'zh-TW': '系統', 'zh-CN': '系统', ja: 'システム', ko: '시스템' },
					items: ['summoning', 'controls', 'combat', 'statuses', 'insight', 'resonance', 'materials', 'resource-stages', 'releases', 'birthdays'].map((p) => ({ slug: `systems/${p}` })),
				},
				{
					// Boss indexes and the enemy line-ups of each chapter (pipeline/enemies.py: sidebar()).
					// Boss pages are not listed; each index links them.
					label: 'Enemies',
					translations: { 'zh-TW': '敵人', 'zh-CN': '敌人', ja: '敵', ko: '적' },
					// Short labels (a line-up shows its chapter code alone): every page carries this group, and full
					// titles push the answer of the longest pages past the first 5,000 characters of their HTML.
					items: [
						{ slug: 'enemies/bosses-story', label: 'Bosses I', translations: { 'zh-TW': '首領 I', 'zh-CN': '首领 I', ja: 'ボス I', ko: '보스 I' } },
						{ slug: 'enemies/bosses-story-2', label: 'Bosses II', translations: { 'zh-TW': '首領 II', 'zh-CN': '首领 II', ja: 'ボス II', ko: '보스 II' } },
						{ slug: 'enemies/bosses-resource', label: 'Resource bosses', translations: { 'zh-TW': '資源關卡首領', 'zh-CN': '资源关卡首领', ja: '資源ステージのボス', ko: '자원 스테이지 보스' } },
						...Array.from({ length: 13 }, (_, i) => `${i + 1}${['ST', 'ND', 'RD'][i] ?? 'TH'}`).map((c) => ({ slug: `enemies/${c.toLowerCase()}`, label: c })),
						{ slug: 'enemies/resource-stages', label: 'Resource stages', translations: { 'zh-TW': '資源關卡', 'zh-CN': '资源关卡', ja: '資源ステージ', ko: '자원 스테이지' } },
						{ slug: 'enemies/bosses-manes', label: "Mane's bosses", translations: { 'zh-TW': '鬃毛郵報首領', 'zh-CN': '鬃毛邮报首领', ja: 'たてがみ手配書のボス', ko: '갈기의 게시판 보스' } },
						{ slug: 'enemies/manes-bulletin', label: "Mane's Bulletin", translations: { 'zh-TW': '鬃毛郵報', 'zh-CN': '鬃毛邮报', ja: 'たてがみ手配書', ko: '갈기의 게시판' } },
						{ slug: 'enemies/bosses-isle', label: 'Isle bosses', translations: { 'zh-TW': '回聲嶼首領', 'zh-CN': '回声屿首领', ja: '残響の島のボス', ko: '메아리의 섬 보스' } },
						{ slug: 'enemies/isle-of-echoes', label: 'Isle of Echoes', translations: { 'zh-TW': '回聲嶼', 'zh-CN': '回声屿', ja: '残響の島', ko: '메아리의 섬' } },
						{ slug: 'enemies/limbo', label: 'Limbo', translations: { 'zh-TW': '深眠域', 'zh-CN': '深眠域', ja: '深眠域', ko: '무의식 영역' } },
						{ slug: 'enemies/lucidscape', label: 'Lucidscape', translations: { 'zh-TW': '醒夢域', 'zh-CN': '醒梦域', ja: '明晰域', ko: '각성 영역' } },
					],
				},
				{
					label: 'Story',
					translations: { 'zh-TW': '劇情', 'zh-CN': '剧情', ja: 'ストーリー', ko: '스토리' },
					items: storySidebar(),
				},
				{
					label: 'Community guides',
					translations: { 'zh-TW': '社群攻略', 'zh-CN': '社群攻略', ja: 'コミュニティ攻略', ko: '커뮤니티 공략' },
					items: communitySidebar(),
				},
			],
			// The heading serif, self-hosted (SIL OFL 1.1): split by Unicode range, so a page
			// downloads only the slices of the characters it shows, at the one weight it uses.
			customCss: [
				'@fontsource/noto-serif-tc/600.css',
				'@fontsource/noto-serif-sc/600.css',
				'@fontsource/noto-serif-jp/600.css',
				'@fontsource/noto-serif-kr/600.css',
				'./src/styles/reverse.css',
			],
			components: {
				// Four overrides: the site name with its links, the answer above the body with the page notes after it, the theme buttons, and the script that opens the site in the dark theme.
				SiteTitle: './src/components/SiteTitle.astro',
				MarkdownContent: './src/components/MarkdownContent.astro',
				ThemeSelect: './src/components/ThemeSelect.astro',
				ThemeProvider: './src/components/ThemeProvider.astro',
			},
			routeMiddleware: './src/routeData.ts',
			credits: false,
			pagination: false,
			expressiveCode: {
				themes: ['night-owl', 'github-light'],
				// `patch` gets diff colours but keeps the literal +/- in the page text.
				// The `diff` language is not used: Expressive Code draws its +/- with CSS,
				// so an agent reading the HTML would not see which lines were added or removed.
				shiki: { langAlias: { patch: 'diff' } },
				styleOverrides: { borderRadius: '0', borderWidth: '1px', frames: { shadowColor: 'transparent' } },
			},
			plugins: [
				starlightLinksValidator({
					exclude: ['/**/*.md', '/*.md', '/llms.txt', '/**/llms.txt', '/index.json', '/**/index.json', '/**/art/**'],
				}),
			],
		}),
		// After Starlight: moves the heading anchor's hidden label to aria-label.
		anchorLabel(),
	],
});
