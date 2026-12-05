import type { FontProvider } from "astro";

import cloudflare from "@astrojs/cloudflare";
import sitemap from "@astrojs/sitemap";
import { defineConfig, envField } from "astro/config";
import { readFile } from "node:fs/promises";
import { createRequire } from "node:module";

import { articles } from "./src/data/articles";

const require = createRequire(import.meta.url);

const fontsource: FontProvider = {
	name: "fontsource-files",
	async resolveFont({ familyName, styles, subsets, weights }) {
		const id = familyName
			.replace(/ Variable$/, "")
			.toLowerCase()
			.replaceAll(" ", "-");
		const directory = `${familyName.endsWith(" Variable") ? "@fontsource-variable" : "@fontsource"}/${id}`;
		const unicodeRanges = JSON.parse(
			await readFile(require.resolve(`${directory}/unicode.json`), "utf8"),
		) as Record<string, string>;

		return {
			fonts: subsets.flatMap((subset) =>
				styles.flatMap((style) =>
					weights.map((weight) => ({
						meta: { subset },
						src: [
							{
								url: require.resolve(
									`${directory}/files/${id}-${subset}-${weight.includes(" ") ? "wght" : weight}-${style}.woff2`,
								),
							},
						],
						style,
						unicodeRange: unicodeRanges[subset].split(","),
						weight,
					})),
				),
			),
		};
	},
};

export default defineConfig({
	adapter: cloudflare({
		imageService: "compile",
	}),
	build: {
		format: "file",
	},
	compressHTML: true,
	env: {
		schema: {
			BREVO_API_KEY: envField.string({
				access: "secret",
				context: "server",
				optional: true,
			}),
			BREVO_DOI_TEMPLATE_ID: envField.number({
				access: "public",
				context: "server",
				default: 1,
			}),
			BREVO_LIST_ID: envField.number({
				access: "public",
				context: "server",
				default: 3,
			}),
			TURNSTILE_SECRET_KEY: envField.string({
				access: "secret",
				context: "server",
				optional: true,
			}),
			TURNSTILE_SITE_KEY: envField.string({
				access: "public",
				context: "client",
				default: "0x4AAAAAAGKekMHvqZY-mKEM",
			}),
		},
	},
	fonts: [
		{
			cssVariable: "--fontFamilyBody",
			fallbacks: ["Inter Variable Fallback", "sans-serif"],
			name: "Inter Variable",
			optimizedFallbacks: false,
			provider: fontsource,
			styles: ["normal"],
			subsets: ["latin", "latin-ext"],
			weights: ["100 900"],
		},
		{
			cssVariable: "--fontFamilyHeading",
			fallbacks: ["Urbanist Variable Fallback", "sans-serif"],
			name: "Urbanist Variable",
			optimizedFallbacks: false,
			provider: fontsource,
			styles: ["normal", "italic"],
			subsets: ["latin", "latin-ext"],
			weights: ["100 900"],
		},
		{
			cssVariable: "--fontFamilyLogo",
			fallbacks: ["Josefin Sans Variable Fallback", "sans-serif"],
			name: "Josefin Sans Variable",
			optimizedFallbacks: false,
			provider: fontsource,
			styles: ["normal"],
			subsets: ["latin", "latin-ext"],
			weights: ["100 700"],
		},
		{
			cssVariable: "--fontFamilyMonospace",
			fallbacks: ["monospace"],
			name: "Geist Mono",
			optimizedFallbacks: false,
			provider: fontsource,
			styles: ["normal"],
			subsets: ["latin", "latin-ext"],
			weights: [400],
		},
	],
	image: {
		layout: "constrained",
		responsiveStyles: true,
	},
	integrations: [sitemap({ filter: (page) => !page.endsWith("/404") })],
	output: "static",
	redirects: {
		"/2024/about": "/",
		"/2024/code-of-conduct": "/code-of-conduct",
		"/2024/faqs": "/info/faqs",
		"/2024/schedule": "/2024/sessions",
		"/2024/travel": "/info/travel",
		"/2025/schedule": "/2025/sessions",
		"/about": "/",
		"/articles": "/info",
		...Object.fromEntries(
			Object.keys(articles).map((slug) => [
				`/articles/${slug}`,
				`/info/${slug}`,
			]),
		),
		"/articles/volunteer-guide": "/info",
		"/faqs": "/info/faqs",
		"/qr": { destination: "/", status: 302 },
		"/schedule": { destination: "/", status: 302 },
		"/sessions": { destination: "/2025/sessions", status: 302 },
		"/speakers": { destination: "/2025/speakers", status: 302 },
		"/travel": "/info/travel",
	},
	session: false,
	site: "https://squiggleconf.com",
	vite: {
		build: {
			assetsInlineLimit: (filePath, content) =>
				filePath.endsWith(".css") ? content.length < 40_000 : undefined,
		},
	},
});
