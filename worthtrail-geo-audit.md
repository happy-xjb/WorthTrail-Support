# worthtrail.app GEO 审计与整改记录（更新于 2026-12-12）

审计对象：`https://worthtrail.app` 对应源仓库 `WorthTrail-Support`（`content/`、`scripts/`、`worker.mjs` 与 `docs/` 构建产物）。

## 当前总评

| 维度 | 当前状态 | 说明 |
| --- | --- | --- |
| AI 可抓取与协议支持 | ★★★★★ | 静态 HTML 零 JS 依赖、每页 `.md`、`worker.mjs` 内容协商（`Accept: text/markdown` + `Vary: Accept`）、分语言 `llms.txt`/`llms-full.txt`（均在阈值内）、`_headers` UTF-8、IndexNow |
| 结构化数据与新鲜度 | ★★★★☆ | JSON-LD `@graph`、`FAQPage`、`BreadcrumbList`、分语言 `sitemap-*.xml` 与 `<lastmod>`、`dateModified` 及页面“最后更新”均齐备；待补站外 `sameAs` |
| 英文 / 简中内容深度 | ★★★★★ | 核心功能专题页（分红、FIRE、定投、定存续存、银行理财、快捷指令/小组件、截图/CSV 导入等）及简中本土对比页（有知有行、雪球、Excel）均已补齐对比表、操作细节与页面级 FAQ |
| 多语言一致性 | ★★★★☆ | 14 种完整语言已统一 `__FACT_LANGUAGES__`（44 种语言）与 17 条 FAQ；日/韩/阿着陆页已扩充正文、6 条 FAQ 及本地化 `featureList`/`offers` 名称 |
| 站外实体权威度（Off-site） | ★★☆☆☆ | `content/site-facts.json` 中 `officialProfiles` 仍为空，需在真实公开外部主页上线后补充 `sameAs` |

## 已完成整改项

- **技术与抓取层**：按语言拆分 `llms.txt`（< 10 KB）与 `llms-full.txt`（< 100 KB）；`docs/_headers` 补齐 `charset=utf-8`；全站生成每页 `index.md` 并接入 `worker.mjs` 内容协商；`robots.txt` 显式放行中英文主流 AI 与搜索爬虫；`sitemap.xml` 拆分为 `en`/`zh`/`i18n` 并带 `<lastmod>`。
- **日期与分享元数据**：全站页面、sitemap 和 JSON-LD 统一输出 `datePublished`、`dateModified` 与可见更新时间；`og:image` 升级为 1200×630 的 `share.png`。
- **内容覆盖与深度**：补齐分红、FIRE、定投、定存续存、房贷还款、期权拆股、截图/CSV 导入、报表备份、快捷指令/小组件、提醒待办、应用锁、Mac 版及简中银行理财（招银/工银/中银/平安/兴银等）专题页，并为各专题页和简中 3 篇竞品对比子页（有知有行、雪球、Excel）补齐对比表、边界说明与页面级 `FAQPage`。
- **多语言与 Schema 修复**：10 种欧洲语言 FAQ 中硬编码的“45 种语言”已统一改为 `__FACT_LANGUAGES__`；日/韩/阿（`ja`/`ko`/`ar`）着陆页已扩充至 5 个核心章节 + 6 条 FAQ，且 `build_site.py` 支持在 `SoftwareApplication` JSON-LD 中输出本地化的 `featureList` 与 `offers` 名称。

## 剩余待办（站外与控制台）

| 优先级 | 事项 | 说明 |
| --- | --- | --- |
| P0 | 站外实体 `sameAs` 与第三方引用 | 将已公开的 GitHub、X、Product Hunt、小红书、少数派等官方主页填入 `content/site-facts.json` 的 `officialProfiles` 并重新构建 |
| P1 | Cloudflare 后台配置巡检 | 确认线上已开启 Always Use HTTPS、`www` 301 跳转主域、以及对 `/llms*.txt`、`/sitemap*.xml`、`/mcp/tools/schema.json` 放行 `Python-urllib` |
| P2 | 日/韩/阿完整多页扩展 | 若日本、韩国或阿拉伯语市场转化提升，再考虑从着陆页升级为含独立 FAQ/对比/指南的完整语言站 |
