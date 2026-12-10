# WorthTrail — Private Net Worth & Portfolio Tracker (iOS, iPadOS & macOS) + Local MCP Server

> **WorthTrail** is a private, local-first net worth and investment portfolio tracker for **iPhone, iPad, and Mac**—with **zero bank logins**, multi-currency tracking, dividend & FIRE planning, a one-time Lifetime purchase option, and a **built-in local MCP (Model Context Protocol) server on iPhone, iPad, and Mac** (loopback on Mac, local-network session on iPhone/iPad for Windows or Mac computers) for Claude Code, Claude Desktop, Codex, and other AI agents.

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
- **Complete multi-currency net worth**: Track global stocks (US, HK, CN A-shares, TW, and international markets), ETFs, mutual funds, crypto, options, fixed-term deposits (CDs/GICs/term deposits), bank wealth products, cash, custom assets (real estate, gold, bonds), and liabilities/loans in 45+ languages.
- **Returns, dividends & FIRE planning**: Daily/weekly/monthly/yearly P&L calendar, cost basis, drawdowns, stock split adjustments, dividend calendar & after-tax passive income, recurring investment (DCA) plans, target allocation rebalancing, FIRE sustainability estimates, Home Screen privacy widgets, and Excel/PDF exports.
- **Transparent pricing**: **Free** includes **all features** (including iCloud sync, FIRE, dividends, rebalancing, reports, widgets, and local MCP) for up to **10 total items**. **WorthTrail Pro** unlocks unlimited assets only: **US$2.99/month**, **US$19.99/year**, or **US$49.99 one-time Lifetime** (CN: ¥22/mo, ¥148/yr, ¥328 Lifetime).

---

## Built-in Local MCP Server (iPhone, iPad & Mac — for Claude Code, Claude Desktop & Codex)

WorthTrail on **iPhone, iPad, and Mac** includes an optional **local Streamable HTTP MCP server** so you can query your net worth, holdings, returns, dividends, and FIRE progress in plain language without uploading your portfolio to a third-party cloud. On Mac it listens on localhost (`127.0.0.1`); on iPhone and iPad it runs as a foreground local-network session over Wi-Fi or Personal Hotspot so AI agents on a nearby Windows or Mac computer can connect directly.

### Specifications

| Property | Value |
| --- | --- |
| **Transport** | Streamable HTTP — Mac: `127.0.0.1` loopback only; iPhone / iPad: local-network session (private Wi-Fi or Personal Hotspot only) |
| **Default Endpoint** | Mac: `http://127.0.0.1:47821/mcp` · iPhone / iPad: `http://<local-ip>:47821/mcp` (port configurable in Settings, `1024–65535`) |
| **Authentication** | `Authorization: Bearer <token>` (stored in Apple Keychain; resettable anytime) |
| **Availability** | Mac: runs while WorthTrail is open and **Settings → Agent Access** is enabled · iPhone / iPad: explicit foreground session while **Agent Access** is on (stops automatically on background or lock) |
| **Pricing** | Included in the Free plan (no paywall on MCP) |

### Quick Connect

Open **WorthTrail → Settings → Agent Access** on Mac, iPhone, or iPad, turn on agent access, and copy your setup prompt or Keychain Bearer token. On Mac use `http://127.0.0.1:47821/mcp`; when connecting from a Windows or Mac computer to WorthTrail on iPhone/iPad, replace `127.0.0.1` with the local IP shown in Settings (and on Windows use `%USERPROFILE%\.claude.json` or `%USERPROFILE%\.codex\config.toml`).

#### Claude Code

```sh
claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \
  --header "Authorization: Bearer YOUR_TOKEN"
```

#### Claude Desktop (`~/.claude.json`)

```json
{
  "mcpServers": {
    "worthtrail": {
      "type": "http",
      "url": "http://127.0.0.1:47821/mcp",
      "headers": {
        "Authorization": "Bearer YOUR_TOKEN"
      }
    }
  }
}
```

#### Codex (`~/.codex/config.toml`)

```toml
[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
http_headers = { "Authorization" = "Bearer YOUR_TOKEN" }
```

### Capabilities & Safety Model

- **Read tools (enabled when Agent Access is on)**:
  - `get_net_worth` — current net worth, total assets, liabilities, cost basis, and daily change
  - `list_positions`, `list_liabilities` — open positions and liabilities by category or currency
  - `get_snapshots`, `get_snapshot_detail` — historical snapshots and daily holding breakdowns
  - `get_performance`, `get_daily_earnings` — period investment performance, money-weighted return curves, and daily earnings by holding
  - Dividends, recurring plans, transaction history, and FIRE projections
- **Write tools (separate opt-in switch)**:
  - Disabled by default; enabling read access never enables writes automatically.
  - **Two-step preview confirmation**: The first call returns a human-readable preview and a short-lived confirmation code. Changes are applied only after you approve the preview and the agent submits the second call with that code. Every change is logged and supports undo.
- **Security guarantees**: Localhost-only (`127.0.0.1`) on Mac; private-LAN-only foreground session with source-IP and `Host`/`Origin` validation on iPhone/iPad; respects App Lock, prompt-injection hygiene on user-entered fields, and instant revocation via toggle, port change, or token reset.

### Example Prompts

- *"What is my current net worth in USD, and how much did my portfolio change this month?"*
- *"Which holdings contributed the most to my P&L over the past 90 days?"*
- *"How much annual dividend and deposit interest income am I projected to receive, and what share of my FIRE spending does it cover?"*
- *"Preview adding 10 shares of AAPL at $225 executed today, and wait for my approval before recording it."*

---

## About This Repository (`worthtrail.app`)

This repository hosts the static website and public support documentation for **WorthTrail** (`https://worthtrail.app`).

### Languages (14)

- **Default (root `/`)**: English (`en`)
- **Chinese**: Simplified Chinese (`/zh/`, `zh-Hans`) & Traditional Chinese (`/zh-hant/`, `zh-Hant`)
- **European & Russian markets**: German (`/de/`), French (`/fr/`), Spanish (`/es/`), Italian (`/it/`), European Portuguese (`/pt-pt/`), Dutch (`/nl/`), Swedish (`/sv/`), Danish (`/da/`), Norwegian (`/no/`), Finnish (`/fi/`), Russian (`/ru/`)

### Pages per Language (6 × 14 = 84 pages)

- `/` (or `/<lang>/`) — Overview (`SoftwareApplication` with `featureList` & `Organization` JSON-LD)
- `/faq/` — FAQ & Product Facts (`FAQPage` JSON-LD)
- `/vs/` — Objective comparison vs Monarch Money, Copilot Money, Kubera, Portfolio Performance, Parqet, getquin, Finary, Sharesight, Snowball Analytics, and spreadsheets
- `/mcp/` — Local MCP server guide for iPhone, iPad & Mac (`TechArticle` JSON-LD)
- `/support/` — Support hub, topic mailto cards, encrypted diagnostics (`.wtdiag`), and troubleshooting
- `/privacy/` — Privacy Policy with data-flow overview and structured legal sections

### Editing & Building

Do not hand-edit generated HTML files under `docs/`. Instead:

1. Edit `content/<lang>.json` (or `scripts/build_site.py` / `docs/assets/style.css`).
2. Run:

```sh
python3 scripts/build_site.py
```

This regenerates all 92 HTML pages (84 core + 8 long-tail), `docs/robots.txt`, and `docs/sitemap.xml` with full `hreflang` alternates.

### IndexNow Auto-Submission

- Key file: `docs/39e536743cc3090292496efe176ccfa6.txt`
- GitHub Action: `.github/workflows/indexnow.yml` automatically submits `docs/sitemap.xml` URLs to `https://api.indexnow.org/indexnow` after pushes to `main`.
- Manual run:

```sh
python3 scripts/submit_indexnow.py
```

### Deployment (Cloudflare Workers Static Assets)

- Build command: *(empty — static files in `docs/` are committed directly)*
- Output directory: `docs` (`wrangler.jsonc`)
- Custom domain: `worthtrail.app`
