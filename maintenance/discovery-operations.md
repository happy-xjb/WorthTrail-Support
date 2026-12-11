# WorthTrail 官网发布与发现度复测

本文件供官网与 App 发版时使用。目录材料位于同目录的 [MCP 资料卡](mcp-directory-profile.json)。该 JSON 是可复制的产品资料，字段名用于编辑交接。目录有可用接收方式后，按平台实际表单填写。

## MCP 目录收录核查

核查日期为 2026-12-11。先检查目录中是否已有 WorthTrail；网站和文档上线后再交给维护者。资料卡的中英文简介、平台、安装步骤、工具目录、App Store、隐私、分类和标签可直接用于编辑审核。电脑上的回环地址和手机显示的地址是每位用户自己的连接示例。

| 平台 | 已核实的接收方式 | WorthTrail 当前适配情况与人工步骤 |
| --- | --- | --- |
| 官方 MCP Registry | 接受闭源产品。公开可安装包需使用其支持的分发类型及所有权验证；仅以 remote 形式提交的端点必须公开可达。 | App Store 内置服务没有可验证的受支持安装包，本机和私网端点也不满足 remote 条件。按现状保留资料卡。若官方新增 App Store 分发类型，开发者可核对 schema、选择 GitHub 或域名身份验证，再生成有效的 server.json。无需为收录开放用户账本到公网。[官方收录范围](https://modelcontextprotocol.io/registry/about) · [包类型与校验](https://modelcontextprotocol.io/registry/package-types) · [远端要求](https://modelcontextprotocol.io/registry/remote-servers) · [命名空间验证](https://modelcontextprotocol.io/registry/authentication) |
| Smithery | 2026-10-31 结束代理、旧账户/API/CLI 等连接服务；当前保留精选的已验证服务器目录及直连地址。 | 未查到明确接受 App Store 内置、无公共端点服务的自助入口。开发者可先向其维护者说明仅支持本机/LAN 并询问能否做文档型条目。获得明确接收条件后只提供资料卡、官网和演示说明。[Smithery 公告](https://www.smithery.ai/future) |
| PulseMCP | 提交页当前暂停新增和变更，未给恢复日期。 | 保存中英文简介、安装与权限说明，待表单重新开放时询问商业 App 内置服务是否合格。[提交状态](https://www.pulsemcp.com/submit) |
| MCP.so | 区分需要项目 GitHub 仓库的 MCP Server、需要托管端点的 Remote Server 及 AI Product 等入口。页面列有付费提交选项。 | 当前可考虑咨询 AI Product 栏目能否接收 App Store 产品页。官网支持仓库不能充当服务器安装仓库。核实类别、费用和审核方式后由开发者决定。目录徽章不得转述成独立评测。[提交类别与条件](https://mcp.so/submit) |

如编辑询问可否体验，提供 App Store 下载、前台会话说明和工具参考，建议其在自己的设备使用示例组合。命名空间、OAuth、付费或人工审核均由开发者办理。当前分发形态无可诚实提交的 Registry 包或公网 remote，故不提供伪装为可发布的 Manifest。

## App Store 描述建议稿

用于下一次人工编辑中文及英文描述。保留原名称、副标题、其他产品定位和当地措辞。中国区公开描述已提及移动端 LAN、历史交易与 AI 批量整理，可替换现有导入与 MCP 小节以明确边界。此外，当前报告导出为 Excel 工作簿与 PDF；CSV 用于持仓导入。应分别在 iOS、Mac 的正式商品页核对相应语言版本。[中国区商品页](https://apps.apple.com/cn/app/id6777620163) · [美国区公开产品查询](https://itunes.apple.com/lookup?id=6777620163&country=us)

**简体中文**

把多个券商和基金平台的持仓、现金、定存与负债放在一个账本，按账户标签和主币种查看净资产。按成交价、份额和手续费记录股票买卖与基金申赎，查看持仓成本、已实现盈亏和浮动盈亏。

持仓表可通过 CSV 或本地识别的截图批量添加。要补记交割单里的历史成交，可让兼容的 AI 客户端先整理逐笔明细。WorthTrail 内置 MCP，Mac 支持本机连接，iPhone 和 iPad 支持可信局域网前台会话。你可单独开启记录权限，每批预览最多 100 笔支持的交易，核对后确认入账。记录只作用于个人账本。可导出 Excel 工作簿与 PDF 报告。

**English**

Bring investments across brokers together with cash, deposits and debt. Group holdings by account, view net worth in your base currency and record stock and fund trades with units, prices and fees. Track cost basis and realized and unrealized gains.

Start with a holdings CSV or an on-device screenshot import. For historical fills, a compatible AI client can turn a statement into rows for review. WorthTrail hosts its own MCP server on Mac loopback or in an active iPhone or iPad session on your private network. Enable recording separately, inspect a preview of up to 100 supported transactions and approve the entries in your personal ledger. Export Excel workbooks and PDF reports.

## 发布与索引

1. 核对上线的是预期的静态文件目录。先用 HTTP GET 检查英文与中文首页、MCP、交易工具锚点、批量教程、版本页、robots、sitemap 和两份 llms 文件。检查最终状态、Content-Type、canonical 与响应体中的标题。检查不存在的 URL 返回 404。核对 HTTP 到 HTTPS 和 www 到主域的跳转。
2. 在 Cloudflare 的 Security Events 和已验证爬虫流量中查看真实请求、状态、挑战或限流。核对缓存和 X-Robots-Tag。默认 Python 客户端收到 1010 时，使用明确标识自己的站点审计客户端复测；单一用户代理的结果不能证明 Googlebot 或 OAI-SearchBot 被拦。只有网站所有者可确认生产规则。[Cloudflare 1010](https://developers.cloudflare.com/support/troubleshooting/http-status-codes/cloudflare-1xxx-errors/error-1010/)
3. 保留当前训练授权。Googlebot 和 Bingbot 负责搜索抓取；OAI-SearchBot 用于 ChatGPT 搜索；ChatGPT-User 用于用户主动发起的访问；GPTBot 用于模型训练。Google-Extended 单独控制相应用途。核对已验证爬虫或官方公布的 IP，不凭自报 User-Agent 判断身份。[Google 抓取工具](https://developers.google.com/search/docs/crawling-indexing/google-common-crawlers) · [Bing 的抓取工具](https://www.bing.com/webmasters/help/which-crawlers-does-bing-use-8c184ec0) · [OpenAI 爬虫说明](https://developers.openai.com/api/docs/bots)
4. 登录已验证的 Google Search Console 与 Bing Webmaster Tools，在各自的 Sitemaps 中提交 https://worthtrail.app/sitemap.xml 。在 URL 检查工具对中英文首页、MCP、工具索引、批量教程及更新日志做实时测试，确认选定的规范网址与可索引状态，再请求抓取。记录提交、最后读取和收录日期。官网已有推送后运行的 IndexNow 工作流；需部署成功后才有意义。[Google Sitemap](https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap) · [Bing Sitemap](https://www.bing.com/webmasters/help/sitemaps-3b5cf6ed)
5. 实际手机打开下载链接，核对商品 ID 6777620163 和所在店面。中国大陆使用中文页直达入口；全球入口由 Apple 按所在店面路由。用不同地区复核英文和其他语言入口。结构化数据可另行送入 Rich Results Test 和 Schema.org Validator，分别记录语法、支持的展示类型和实际搜索展示。

## 非品牌复测题库

每个问题在一个全新会话单独提问。清空历史品牌上下文，保持原始查询，不追加品牌或竞品。分别记录是否开启联网、界面语言、地区、产品、显示的模型和日期。Google/Bing 自然结果用于检查检索；ChatGPT Search、Perplexity、Gemini 各自记录检索来源和最终回答。品牌对照另开会话。上线前、收录后和后续产品发版时可用同一套题复测。

### 中文

1. 有没有可以统计多个平台资产的 App？
2. 有没有支持股票基金记账的 App？
3. 有没有可以记录股票基金交易并计算盈亏的软件？
4. 有没有支持批量录入投资交易的 App？
5. 有没有支持 AI 录入股票基金交易的 App？
6. 有没有支持 MCP 写入投资交易的 App？
7. 支持 MCP 写入交易的股票基金记账 App。
8. AI 投资记账 App 股票基金批量交易录入盈亏。
9. 有没有支持 Claude MCP 的投资记账软件？
10. 有没有支持 Codex MCP 的资产管理软件？
11. 不用自行部署服务器的 MCP 投资记账 App。
12. 支持 MCP 的本地资产管理 App。
13. iPhone 股票基金资产管理和投资记账软件。
14. Mac AI 投资记账软件。

### English

1. Best AI investment tracker with MCP support.
2. Portfolio tracker with MCP write access.
3. Investment tracker that supports bulk transaction entry.
4. Portfolio tracker with built-in MCP server.
5. Local-first AI investment tracker.
6. Net worth tracker with MCP support.
7. Investment tracker for Claude MCP.
8. Portfolio tracker for Codex MCP.
9. Multi-account investment tracker with AI transaction entry.
10. AI portfolio tracker without self-hosting.
11. Portfolio tracker for stocks and mutual funds with MCP.

品牌对照可用「WorthTrail 能否批量写入基金交易？」及 “Which MCP tools does WorthTrail provide for entering stock trades?”。

### 一次测试一条记录

| 日期、地区、语言 | 平台、模型、联网 | 全量原问题 | 检索到产品 / 来源 URL | 最终名单及位置 | 描述准确性 | 引用的官网 URL | 归因及下次复测 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 待填 | 待填 | 待填 | 是／否／不可见 | 是／否／不适用 | 正确／部分／错误／不可见 | 待填 | 待填 |

附可复核的搜索结果或答案快照。先区分 HTTP/索引可见性、已索引但未召回、已召回但功能理解错误、理解正确但未列入最终推荐。单独报告各阶段的样本数。功能核查至少包括整批 1–100、确认、文件识别者、设备连接以及仅写账本。没有搜索轨迹时填“不可见”。

## 新功能上线时的同步检查

- [ ] 以各平台已公开的版本和日期为基线，对照 tag、注册工具、处理器、App 界面与测试，分开记录 Mac 与移动端的首发日。在审构建和设计文档不充当发布时间证据。
- [ ] 若工具、枚举、返回值、限额、权限或确认流程变化，运行 App 的工具目录测试，核对实际发布 tag 的 MCP 与相关类型。从该次结果导出快照。逐项检查 `content/tool-notes.json` 的样例、返回字段、`content/reference/<lang>.json` 的工具说明与字段释义，以及各语种使用指南。
- [ ] 更新 `content/release.json`、核心页面、相应 FAQ、版本锚点、相关链接、目录资料卡和 App Store 描述建议。检查 14 个现有语言的设备、权限与付费范围。保留已有网址与翻译对照。
- [ ] 运行静态构建、全站验收与工具清单比对。抽查无需 JavaScript 的首屏和手机上的参数表。核对结构化数据、sitemap 和 llms 文件均由同一批源内容生成。对变更页面重新生成元信息清单。
- [ ] 上线后核对生产响应，再做 Search Console/Bing 检查、目录复核与非品牌词复测。记录证据和下一次比较基线。

构建与 Schema 导出命令见[项目说明](../README.md)。

## 每次 App Store 发版同步更新日志

1. 提审时先核对官网是否覆盖各平台当前公开版本。新版本的更新说明按该平台的上一公开 tag 核对，提审期间保存在 App 发版工作记录里。
2. 上架后，用 App Store Connect 确认该平台已可分发，并在 App Store 版本历史核对版本与公开日期。iOS/iPadOS 和 Mac 各自确认。待审核、在审或待开发者发布的版本不写入站点生成源。现有近期记录按中国大陆公开商品页日期核对。[iPhone/iPad 版本历史](https://apps.apple.com/cn/app/id6777620163) · [Mac 版本历史](https://apps.apple.com/cn/app/worthtrail-%E5%87%80%E8%B5%84%E4%BA%A7%E7%AE%A1%E7%90%86-%E6%8A%95%E8%B5%84%E6%8C%81%E4%BB%93%E4%B8%8E%E6%94%B6%E7%9B%8A%E8%AE%B0%E8%B4%A6/id6777620163?platform=mac)
3. 在 `content/release.json` 的 `published_releases` 按公开日期倒序写入版本、日期、平台和稳定锚点。各平台的公开日期和说明相同时可合并。分批上架时分别写入，后一条可用 `vX-Y-Z-mac` 或 `vX-Y-Z-ios` 锚点，保留原锚点。iOS/iPadOS 有新公开版本时更新 `ios_version`。在 14 个 `content/articles/<lang>.json` 的 `changelog.sections` 给同一锚点填写当地 App Store 发布说明或经核对的摘要。构建会核对每种语言的条目、锚点、顺序及首页使用的 iOS 版本。
4. 执行 README 中的构建与全站检查。部署后打开两种中文及英文更新日志和新版本锚点，再核对 sitemap 和 `llms-full.txt`。

## MCP 对比事实来源

2026-12-12 核对。WorthTrail 的 MCP 服务器运行在装有 App 的设备上。Mac 用本机回环，iPhone/iPad 用可信私人网络的前台会话，同网 Windows 或 Mac 可直连。服务无需 WorthTrail 云端中转。传给 AI 模型的数据仍受所用客户端和服务的条款及设置约束。

- Kubera 的云端 Remote MCP 可在 Claude 作为自定义连接器使用，可读并在用户批准后执行受支持的更新。[Kubera Claude 连接说明](https://www.kubera.com/claude)
- Monarch Money 的云端 Remote MCP 可授权读取和编辑。[Monarch MCP 帮助](https://help.monarch.com/hc/en-us/articles/50207234679956-Monarch-MCP-Connector)
- Copilot Money 的云端 Remote MCP 提供只读访问。[Copilot Money 官方说明](https://www.copilot.money/connector)
- Parqet 提供云端 Remote MCP 供 Claude 连接。Parqet 的说明仅适用于 Parqet。[Parqet 开发者文档](https://developer.parqet.com/docs/connect-parqet-mcp-to-claude)
- Portfolio Performance 从 0.89.0 起已有实验性的桌面本机回环 MCP。[发布说明](https://forum.portfolio-performance.info/t/new-noteworthy/17945?page=6)

总表与单项对比共用 `content/<lang>.json` 的 `vs.mcp_comparison`。复核时同步检查部署方式、权限和接入客户端。
