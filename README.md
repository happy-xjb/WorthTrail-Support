# WorthTrail — Private Net Worth & Portfolio Tracker (iOS, iPadOS & macOS) + Local MCP Server

> WorthTrail tracks net worth, investments, cash and debt across accounts on iPhone, iPad and Mac. Its built-in MCP server can read holdings and performance and record approved stock, fund and cash entries in a local-first ledger. The current mainland China listing is **WorthTrail - 净资产管理、投资持仓与收益记账**.

- **Website**: [https://worthtrail.app](https://worthtrail.app/) ([简体中文](https://worthtrail.app/zh/))
- **App Store (iPhone, iPad & Mac)**: [https://apps.apple.com/app/id6777620163](https://apps.apple.com/app/id6777620163)
- **Local MCP Setup Guide**: [https://worthtrail.app/mcp/](https://worthtrail.app/mcp/)
- **Comparisons**: [https://worthtrail.app/vs/](https://worthtrail.app/vs/)
- **FAQ & Product Facts**: [https://worthtrail.app/faq/](https://worthtrail.app/faq/)
- **LLM Reference**: [`llms.txt`](https://worthtrail.app/llms.txt) · [`llms-full.txt`](https://worthtrail.app/llms-full.txt)
- **Support**: `support@worthtrail.app` · [https://worthtrail.app/support/](https://worthtrail.app/support/)

---

## Why WorthTrail

- **Privacy-first, no bank login**: No Plaid, no bank or brokerage credentials, no vendor cloud server, no ads, and no third-party analytics SDKs. Data stays on-device (Apple SwiftData) with optional sync via your private Apple iCloud (CloudKit) database and password-encrypted local backups.
- **Complete multi-currency net worth**: Track global stocks (US, HK, CN A-shares, TW, and international markets), ETFs, mutual funds, crypto, options, fixed-term deposits (CDs/GICs/term deposits), bank wealth products, cash, custom assets (real estate, gold, bonds), and liabilities/loans. See [supported languages](https://worthtrail.app/faq/).
- **Returns, dividends & FIRE planning**: Daily/weekly/monthly/yearly P&L calendar, cost basis, drawdowns, stock split adjustments, dividend calendar & after-tax passive income, recurring investment (DCA) plans, target allocation rebalancing, FIRE sustainability estimates, Home Screen privacy widgets, and Excel/PDF exports.
- **Transparent pricing**: **Free** includes all features within the item limit. **WorthTrail Pro** removes that limit. See [pricing and storefront terms](https://worthtrail.app/?lang=en#pricing).

---

## Built-in MCP

Mac listens on loopback. iPhone and iPad host a foreground session while the Agent Access screen is open on trusted Wi-Fi or Personal Hotspot. The default port is 47821, the transport is Streamable HTTP and the client sends a Keychain-backed Bearer token. A local Claude Code or Codex client can reach the device. The client and its model provider handle any files or data shared with them.

Read tools can report net worth, positions, realized and unrealized results and history. The user can enable recording separately. The client shows the preview and obtains approval before submitting the same arguments with the one-use confirmation code. The native transaction batch accepts 1–100 rows and commits them in supplied order. A commit error restores the prior portfolio state. Undo eligibility is reported per change.

- [MCP setup, permissions and examples](https://worthtrail.app/mcp/)
- [Tool reference and input schemas](https://worthtrail.app/mcp/tools/)
- [Historical statement entry](https://worthtrail.app/guides/bulk-investment-transactions/)
- [Release history](https://worthtrail.app/changelog/)

## About This Repository (`worthtrail.app`)

This repository hosts the static website and public support documentation for **WorthTrail** (`https://worthtrail.app`).

### Languages (14)

- **Home entry (`/`)**: follows the browser's preferred languages and falls back to English (`en`). A language chosen in the site menu takes precedence on later visits. Language-specific URLs open directly.
- **Chinese**: Simplified Chinese (`/zh/`, `zh-Hans`) & Traditional Chinese (`/zh-hant/`, `zh-Hant`)
- **European & Russian markets**: German (`/de/`), French (`/fr/`), Spanish (`/es/`), Italian (`/it/`), European Portuguese (`/pt-pt/`), Dutch (`/nl/`), Swedish (`/sv/`), Danish (`/da/`), Norwegian (`/no/`), Finnish (`/fi/`), Russian (`/ru/`)
- **Localized overviews**: Japanese (`/ja/`), Korean (`/ko/`), Arabic (`/ar/`)

### Pages per language

- `/` (or `/<lang>/`) — Overview (`SoftwareApplication` with `featureList` & `Organization` JSON-LD)
- `/faq/` — FAQ & Product Facts (`FAQPage` JSON-LD)
- `/vs/` — Investment tracker comparisons. The Simplified Chinese edition compares 有知有行、雪球、随手记、钱迹、Excel and fund holding views from 支付宝 and 天天基金.
- `/guides/` — Localized guide index
- `/mcp/` — Local MCP server guide for iPhone, iPad & Mac (`TechArticle` JSON-LD)
- `/changelog/` — Published versions and changes by platform
- `/support/` — Support hub, topic mailto cards, encrypted diagnostics (`.wtdiag`), and troubleshooting
- `/privacy/` — Privacy Policy with data-flow overview and structured legal sections

The 14 full editions also include the MCP tool directory, seven tool families, seven investment and MCP guides, and the release history. English and Simplified Chinese include additional feature guides. A route lists hreflang alternatives for its published translations.

### Editing & Building

Edit the content and templates to change the generated files under `docs/`. Update shared product facts and storefront prices in `content/site-facts.json`. Simplified Chinese pages use the China mainland storefront. Locale files supply the surrounding copy and regional price notices. Check storefront prices against the [U.S. listing](https://apps.apple.com/us/app/id6777620163) and [China mainland listing](https://apps.apple.com/cn/app/id6777620163).

Use title case for English site navigation labels and sentence case for explanatory headings and action copy. Preserve official product names and the capitalization of labels quoted from the app.

1. Edit `content/<lang>.json` (or `scripts/build_site.py` / `docs/assets/style.css`).
2. When editing page content, record the UTC date of the substantive change and rebuild.

```sh
python3 scripts/build_site.py --refresh-dates YYYY-MM-DD
python3 scripts/check_site.py --inventory maintenance/page-inventory.json
```

The build writes HTML, per-page Markdown, a sitemap index with English, Simplified Chinese and other-language sitemaps, per-language `llms.txt` and `llms-full.txt`, and public MCP input schemas. It checks the page's JSON record for `updatedAt` or `dateModified`, then checks the editorial metadata in `content/page-editions.json` for the current edition. Use `YYYY-MM-DD` for a UTC calendar date or an ISO timestamp with a time zone offset. `--refresh-dates` records the supplied date for added pages and pages whose main content, title or description changed. Include the updated edition manifest with source changes and generated files.

Without an explicit date, the build uses the latest Git committer timestamp across that page's content sources and converts it to a UTC date. Sitemap `lastmod`, JSON-LD `dateModified` and the visible update all use that result. Future dates are discarded. When full Git history or a reliable date is unavailable, the build omits the update date. For a reproducible rebuild, run `python3 scripts/build_site.py` with full Git history.

The read-only pull request check rebuilds and compares the published files and page inventory. To run the checks locally:

```sh
python3 scripts/check_site.py --inventory maintenance/page-inventory.json
```

The PR workflow also runs `--strict` with html5lib and jsonschema to check HTML5 and example values, including the rows inside a native transaction batch.

For a release that changes MCP, run the public catalog test on the corresponding app source (keep the output bundle outside the repository):

```sh
cd ../WorthTrail
xcodebuild -project WorthTrail.xcodeproj -scheme WorthTrail \\
  -destination 'id=1C36D22C-9243-49B4-B444-98432148C33A' \\
  -only-testing:WorthTrailTests/AgentAccessMCPTests/testPublicToolCatalog \\
  -resultBundlePath /tmp/worthtrail-verify/catalog-release.xcresult test
cd ../WorthTrail-Support
python3 scripts/sync_tool_catalog.py /tmp/worthtrail-verify/catalog-release.xcresult
```

The last command compares the public snapshot with the real JSON-RPC `tools/list` test attachment. Use `--write` for a reviewed release update, update examples and field translations, then rebuild. Use a fresh result-bundle path on a repeat run. [Directory materials, search checks and release checklist](maintenance/discovery-operations.md).

For each App Store release, update the changelog after confirming the public version and release date for that platform. Release facts in `content/release.json` are shared by all localized changelogs. [Changelog workflow](maintenance/discovery-operations.md#每次-app-store-发版同步更新日志).

### IndexNow Auto-Submission

- Key file: `docs/39e536743cc3090292496efe176ccfa6.txt`
- GitHub Action: `.github/workflows/indexnow.yml` submits the page URLs in all three child sitemaps to `https://api.indexnow.org/indexnow` after matching pushes to `main`.
- Manual run:

```sh
python3 scripts/submit_indexnow.py
```

### Deployment (Cloudflare Workers Static Assets)

- Build command: *(empty — static files in `docs/` are committed directly)*
- Output directory: `docs` (`wrangler.jsonc`)
- Custom domain: `worthtrail.app`
- Deploy `worker.mjs`, `wrangler.jsonc` and the generated assets in the same Worker version. The Worker serves the generated Markdown representation for page requests that prefer `text/markdown` and includes `Vary: Accept` on negotiated responses.
- If a zone Cache Rule caches page responses, configure its `Vary` action for `Accept` to `passthrough`, or bypass the cache for those page responses. [Cloudflare cache rule settings](https://developers.cloudflare.com/cache/how-to/cache-rules/settings/#vary)
- HTML requests for directory-page aliases receive HTTP 308 redirects to their canonical trailing-slash URLs via `docs/_redirects`.
- The zone redirects HTTP to HTTPS and `www.worthtrail.app` to the apex, preserving paths and query strings.
- The custom rule **Allow Python urllib on public crawler files** skips Browser Integrity Check for `Python-urllib/` GET/HEAD requests to the robots file, sitemap, public tool schema, and localized LLM indexes on the apex.
- Include `/sitemap-en.xml`, `/sitemap-zh.xml` and `/sitemap-i18n.xml` in that rule when checking the child sitemaps with Python.

If a Cloudflare Pages project builds from source, set the build output directory to `docs`. Use the following build command to recover history in shallow checkouts.

```sh
(git fetch --unshallow || true) && python3 scripts/build_site.py
```
