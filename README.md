<h1 align="center">SquiggleConf</h1>

<p align="center">Website for SquiggleConf: a conference for excellent web dev tooling</p>

<p align="center">
	<!-- prettier-ignore-start -->
	<!-- ALL-CONTRIBUTORS-BADGE:START - Do not remove or modify this section -->
	<a href="#contributors" target="_blank"><img alt="👪 All Contributors: 11" src="https://img.shields.io/badge/%F0%9F%91%AA_all_contributors-11-21bb42.svg" /></a>
<!-- ALL-CONTRIBUTORS-BADGE:END -->
	<!-- prettier-ignore-end -->
	<a href="https://github.com/SquiggleTools/SquiggleConf.com/blob/main/.github/CODE_OF_CONDUCT.md" target="_blank"><img alt="🤝 Code of Conduct: Kept" src="https://img.shields.io/badge/%F0%9F%A4%9D_code_of_conduct-kept-21bb42" /></a>
	<a href="https://github.com/SquiggleTools/SquiggleConf.com/blob/main/LICENSE.md" target="_blank"><img alt="📝 License: MIT" src="https://img.shields.io/badge/%F0%9F%93%9D_license-MIT-21bb42.svg"></a>
	<img alt="💪 TypeScript: Strict" src="https://img.shields.io/badge/%F0%9F%92%AA_typescript-strict-21bb42.svg" />
</p>

## Usage

```shell
pnpm i
pnpm dev
```

### Environment Variables

To get the newsletter API running, copy `.env.template` to an `.env` file and fill in the Brevo API key value from our password manager.
This is not necessary unless you want to work on the newsletter API.

### Maps

The map assets, source data, and regeneration instructions are in [src/assets/maps](src/assets/maps/README.md).

## Cloudflare Deployment

This project deploys to Cloudflare Workers and does not use GitHub Actions.
Day-to-day development stays the same: `pnpm dev`.

### One-Time Setup

1. Connect this GitHub repository to a Cloudflare Worker in the Cloudflare dashboard.
2. Use the `main` branch as production.
3. Let Cloudflare create the preview deployment flow for other branches.
4. Set `BREVO_API_KEY` and `TURNSTILE_SECRET_KEY` as secrets in the Cloudflare dashboard.

### Immediate Manual Deploy

If you need to cut over production immediately, deploy directly from this repo:

```shell
pnpm build
npx wrangler deploy -c dist/server/wrangler.json
```

The build writes a complete worker config to `dist/server/wrangler.json` from the settings in `wrangler.toml`.

### CI Behavior

- Pushes to `main` deploy the production worker.
- Pushes to other branches create preview deployments in Cloudflare.

### Why No Local Deploy Command

The old Vercel flow centered on pushing to the repo and letting the platform handle deployment.
This setup keeps the same feel: you develop locally with Astro, then push to GitHub and let Cloudflare handle deployment.

## Contributors

<!-- spellchecker: disable -->
<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->
<table>
  <tbody>
    <tr>
      <td align="center" valign="top" width="14.28%"><a href="https://lichter.io"><img src="https://avatars.githubusercontent.com/u/640208?v=4&size=100" width="100px" height="100px" alt="Alexander Lichter"/><br /><sub><b>Alexander Lichter</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=thealexlichter" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="http://ceci.dev"><img src="https://avatars.githubusercontent.com/u/10601897?v=4&size=100" width="100px" height="100px" alt="Ceci"/><br /><sub><b>Ceci</b></sub></a><br /><a href="#maintenance-ceci21" title="Maintenance">🚧</a></td>
      <td align="center" valign="top" width="14.28%"><a href="http://webforeveryone.us"><img src="https://avatars.githubusercontent.com/u/115652409?v=4&size=100" width="100px" height="100px" alt="Corina Murg"/><br /><sub><b>Corina Murg</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/issues?q=author%3Acorinamurg" title="Bug reports">🐛</a></td>
      <td align="center" valign="top" width="14.28%"><a href="http://youtube.com/@MichiganTypeScript"><img src="https://avatars.githubusercontent.com/u/15232461?v=4&size=100" width="100px" height="100px" alt="Dimitri Mitropoulos"/><br /><sub><b>Dimitri Mitropoulos</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=dimitropoulos" title="Code">💻</a> <a href="#maintenance-dimitropoulos" title="Maintenance">🚧</a></td>
      <td align="center" valign="top" width="14.28%"><a href="http://www.joshuakgoldberg.com/"><img src="https://avatars.githubusercontent.com/u/3335181?v=4&size=100" width="100px" height="100px" alt="Josh Goldberg ✨"/><br /><sub><b>Josh Goldberg ✨</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=JoshuaKGoldberg" title="Code">💻</a> <a href="#content-JoshuaKGoldberg" title="Content">🖋</a> <a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=JoshuaKGoldberg" title="Documentation">📖</a> <a href="#ideas-JoshuaKGoldberg" title="Ideas, Planning, & Feedback">🤔</a> <a href="#infra-JoshuaKGoldberg" title="Infrastructure (Hosting, Build-Tools, etc)">🚇</a> <a href="#maintenance-JoshuaKGoldberg" title="Maintenance">🚧</a> <a href="#projectManagement-JoshuaKGoldberg" title="Project Management">📆</a> <a href="#tool-JoshuaKGoldberg" title="Tools">🔧</a> <a href="https://github.com/SquiggleTools/SquiggleConf.com/issues?q=author%3AJoshuaKGoldberg" title="Bug reports">🐛</a></td>
      <td align="center" valign="top" width="14.28%"><a href="http://www.kevinzc.com"><img src="https://avatars.githubusercontent.com/u/46791833?v=4&size=100" width="100px" height="100px" alt="Kevin"/><br /><sub><b>Kevin</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=kevinzunigacuellar" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://nicr.dev"><img src="https://avatars.githubusercontent.com/u/7000710?v=4&size=100" width="100px" height="100px" alt="Nicolò Ribaudo"/><br /><sub><b>Nicolò Ribaudo</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=nicolo-ribaudo" title="Code">💻</a></td>
    </tr>
    <tr>
      <td align="center" valign="top" width="14.28%"><a href="http://ducktyped.dev"><img src="https://avatars.githubusercontent.com/u/1930213?v=4&size=100" width="100px" height="100px" alt="Ryan Waskiewicz"/><br /><sub><b>Ryan Waskiewicz</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=rwaskiewicz" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://varunshukla07.vercel.app/"><img src="https://avatars.githubusercontent.com/u/94779584?v=4&size=100" width="100px" height="100px" alt="Varun Shukla"/><br /><sub><b>Varun Shukla</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=varunshukla07" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/Yonava"><img src="https://avatars.githubusercontent.com/u/76519301?v=4&size=100" width="100px" height="100px" alt="Yona Alexander Voss-Andreae"/><br /><sub><b>Yona Alexander Voss-Andreae</b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=yonava" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://yufa-li.com/"><img src="https://avatars.githubusercontent.com/u/112290188?v=4&size=100" width="100px" height="100px" alt="Yufa "/><br /><sub><b>Yufa </b></sub></a><br /><a href="https://github.com/SquiggleTools/SquiggleConf.com/commits?author=01001101ck" title="Code">💻</a></td>
    </tr>
  </tbody>
</table>

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->

<!-- ALL-CONTRIBUTORS-LIST:END -->
<!-- spellchecker: enable -->

> 💙 This package was templated with [`create-typescript-app`](https://github.com/JoshuaKGoldberg/create-typescript-app).
