"""Build bilingual guides and tool families from public copy and the released tools/list."""
from __future__ import annotations

import html
import json
from html.parser import HTMLParser
from pathlib import Path

GROUPS = {
    "portfolio": ("Portfolio, performance and snapshots", "资产、收益与历史快照"),
    "transactions": ("Investment transactions and cash", "投资交易与现金流水"),
    "assets": ("Holdings, accounts and tags", "持仓、现金账户与标签"),
    "income": ("Dividends and statement reconciliation", "分红与账单对账"),
    "plans": ("Liabilities, deposits and recurring plans", "负债、定存与定期计划"),
    "options": ("Option contracts and settlement", "期权合约与交割"),
    "access": ("Agent changes and backups", "Agent 变更日志与备份"),
}


def breadcrumb_html(crumbs: list[dict]) -> str:
    links = [f'<a href="{html.escape(c["path"])}">{html.escape(c["name"])}</a>' for c in crumbs[:-1]]
    links.append(f'<span aria-current="page">{html.escape(crumbs[-1]["name"])}</span>')
    return '<div class="container-narrow crumbs">' + ' / '.join(links) + '</div>'


def sections_html(sections: list[dict]) -> str:
    rows = []
    for section in sections:
        anchor = f' id="{html.escape(section["id"])}"' if section.get("id") else ""
        rows.append(f'<section{anchor}><h2>{html.escape(section["heading"])}</h2>{section["body"]}</section>')
    return "\n".join(rows)


def related_section(links: list[dict], zh: bool) -> str:
    if not links:
        return ""
    rows = "".join(f'<li><a href="{html.escape(x["path"])}">{html.escape(x["title"])}</a></li>' for x in links)
    return f'<section><h2>{"延伸阅读" if zh else "Related guides"}</h2><ul>{rows}</ul></section>'


class TextReader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in ("p", "li", "h2", "h3", "pre", "section"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("p", "li", "pre", "h2", "h3"):
            self.parts.append("\n")

    def handle_data(self, data):
        self.parts.append(data)


def plain_text(markup: str) -> str:
    reader = TextReader()
    reader.feed(markup)
    return "\n".join(line.strip() for line in "".join(reader.parts).splitlines() if line.strip())


def render_body(article: dict, zh: bool) -> str:
    body = sections_html(article["sections"]) + article.get("reference", "")
    if article.get("faq"):
        body += f'<section><h2>{"常见问题" if zh else "Frequently asked questions"}</h2>'
        for question, answer in article["faq"]:
            body += f'<h3>{html.escape(question)}</h3><p>{html.escape(answer)}</p>'
        body += "</section>"
    if article.get("availability"):
        body += f'<p class="availability">{html.escape(article["availability"])}</p>'
    return body


def schema_rows(schema: dict, tool: str, zh: bool, glossary: dict, prefix: str = "") -> list[str]:
    rows = []
    fields = schema.get("properties", {})
    for key in sorted(fields, key=lambda k: (k == "confirmation", k not in schema.get("required", []), k)):
        field = fields[key]
        param = prefix + key
        dtype = field.get("type", "")
        dtype = " | ".join(dtype) if isinstance(dtype, list) else dtype
        if dtype == "array":
            dtype += "[" + field["items"].get("type", "any") + "]"
        required = key in schema.get("required", [])
        need = ("必填" if required else "可选") if zh else ("Required" if required else "Optional")
        desc = field.get("description", "")
        if zh and desc:
            desc = glossary[desc]
        if tool == "search_assets" and key == "currency":
            desc = "可选，筛选搜索结果的币种。" if zh else "Optional currency filter on search results."
        if (tool, param) in (("record_statement_dividend", "currency"), ("record_reconciliation", "dividends[].currency")):
            desc = "股息币种，省略时使用持仓币种。" if zh else "Dividend currency. Defaults to the holding currency."
        rules = [f'{k} = {json.dumps(v, ensure_ascii=False)}' for k, v in field.items()
                 if k not in ("type", "description", "items", "properties", "required", "enum")]
        if "enum" in field:
            rules.insert(0, " · ".join(str(x) for x in field["enum"]))
        if field.get("items", {}).get("description"):
            item_desc = field["items"]["description"]
            rules.append(glossary[item_desc] if zh else item_desc)
        details = html.escape(desc)
        if rules:
            details += '<div class="parameter-rule">' + html.escape(" / ".join(rules)) + "</div>"
        rows.append(f'<tr><th scope="row"><code>{html.escape(param)}</code></th>'
                    f'<td>{html.escape(dtype)}<br>{need}</td><td>{details or "—"}</td></tr>')
        rows.extend(schema_rows(field.get("items", {}), tool, zh, glossary, param + "[]."))
        if "properties" in field:
            rows.extend(schema_rows(field, tool, zh, glossary, param + "."))
    return rows


def reference_section(tool: dict, note: dict, zh: bool, glossary: dict) -> str:
    name = tool["name"]
    write = not tool["annotations"]["readOnlyHint"]
    mode = ("写入 · 需开启记录并确认预览" if zh else "Write · recording permission and confirmed preview") if write else (
        "读取 · 需开启 Agent 访问并解锁" if zh else "Read · Agent Access enabled and app unlocked")
    result = note["zh" if zh else "en"]
    fields = schema_rows(tool["inputSchema"], name, zh, glossary)
    table = "<p>无输入参数。</p>" if zh else "<p>No arguments.</p>"
    if fields:
        headings = ("参数", "类型与必填项", "含义、默认值与限制") if zh else ("Argument", "Type and presence", "Meaning, defaults and constraints")
        table = ('<div class="table-wrap"><table class="parameters"><thead><tr>' +
                 "".join(f'<th scope="col">{h}</th>' for h in headings) +
                 "</tr></thead><tbody>" + "".join(fields) + "</tbody></table></div>")
    keys = note.get("result_fields", ["status", "preview", "change_id", "can_undo"])
    if name == "undo_agent_change":
        keys = ["status", "preview"]
    if name in ("add_market_asset", "add_manual_asset", "add_cash_account", "add_option_position"):
        keys = [*keys, "asset_id"]
    if name == "add_market_assets":
        keys = [*keys, "asset_ids"]
    key_html = " · ".join(f"<code>{key}</code>" for key in keys)
    label = "返回字段（按记录类型）" if zh else "Result fields (as applicable)"
    example = json.dumps({"name": name, "arguments": note["example"]}, ensure_ascii=False, indent=2)
    return (f'<section id="{name}" class="tool"><h2><code>{name}</code></h2><p>{mode}</p>'
            f'<p>{html.escape(result)}</p><p>{label} · {key_html}</p>{table}<h3>{"调用示例" if zh else "Example call"} · tools/call</h3>'
            f'<pre><code>{html.escape(example)}</code></pre></section>')


def load_articles(content: Path, catalog: list[dict], release: dict) -> dict:
    notes = json.loads((content / "tool-notes.json").read_text())
    if {t["name"] for t in catalog} != set(notes):
        raise ValueError("Reconcile editorial coverage with the released tools/list catalog")
    glossary = json.loads((content / "schema-zh-Hans.json").read_text())
    by_lang = {}
    for lang in ("en", "zh-Hans"):
        zh = lang == "zh-Hans"
        prefix = "/zh/" if zh else "/"
        pages = json.loads((content / "articles" / f"{lang}.json").read_text())
        group_links = []
        for group, titles in GROUPS.items():
            members = [t for t in catalog if notes[t["name"]]["group"] == group]
            if not members:
                raise ValueError(f"Empty tool family: {group}")
            title = titles[int(zh)]
            page = "mcp/tools/" + group
            group_links.append(page)
            lead = ("本页列出" + title + "工具的权限、入参、结果和调用示例。" if zh else
                    f"Permissions, inputs, results and example calls for {title.lower()} tools.")
            member_links = [f'<a href="#{t["name"]}"><code>{t["name"]}</code></a>' for t in members]
            sections = [{"heading": "本页工具" if zh else "Tools on this page",
                         "body": '<ul class="tool-index">' + ''.join(f"<li>{link}</li>" for link in member_links) + "</ul>"}]
            reference = "\n".join(reference_section(t, notes[t["name"]], zh, glossary) for t in members)
            pages[page] = {
                "title": title + (" | WorthTrail MCP 工具参考" if zh else " | WorthTrail MCP reference"),
                "h1": title, "description": lead, "lead": lead,
                "sections": sections, "reference": reference,
                "related": ["mcp/tools", "mcp", "changelog"],
            }
        index = pages["mcp/tools"]
        index["lead"] = index["lead"].replace("{version}", release["catalog_tag"].lstrip("v"))
        currencies = " · ".join(release["currencies"])
        label = "支持的币种代码" if zh else "Supported currency codes"
        index["sections"].append({"heading": label, "body": f"<p>{currencies}</p>"})
        rows = []
        for page in group_links:
            group = page.rsplit("/", 1)[1]
            tools = [t["name"] for t in catalog if notes[t["name"]]["group"] == group]
            dest = prefix + page + "/"
            rows.append(f'<li><a href="{dest}">{pages[page]["h1"]}</a> ({len(tools)})<br>' +
                        ", ".join(f'<a href="{dest}#{n}"><code>{n}</code></a>' for n in tools) + "</li>")
        index["sections"].insert(0, {"heading": "按任务查工具" if zh else "Find a tool by task",
                                    "body": '<ul class="tool-index">' + "".join(rows) + "</ul>"})
        core = json.loads((content / (lang + ".json")).read_text())
        for path, article in pages.items():
            if "availability" in article:
                article["availability"] = article["availability"].replace("{version}", release["catalog_tag"].lstrip("v"))
            if path.startswith("mcp/tools/"):
                article["lead"] += (f' 核对版本 {release["catalog_tag"]}。先读<a href="{prefix}mcp/tools/#protocol">通用权限、结果、错误和重试规则</a>。'
                    if zh else f' Verified against {release["catalog_tag"]}. Read the <a href="{prefix}mcp/tools/#protocol">shared permission, response, error and retry rules</a>.')
            links = []
            for target in article.get("related", []):
                label = pages[target]["h1"] if target in pages else core[target]["h1"]
                links.append({"path": prefix + target + "/", "title": label})
            article["related"] = links
        by_lang[lang] = pages
    if by_lang["en"].keys() != by_lang["zh-Hans"].keys():
        raise ValueError("Missing article translation")
    return by_lang


def render_llms(docs, origin, app_store, localized, articles, catalog):
    short = ["# WorthTrail", "", f"> {plain_text(localized['en']['home']['hero_lead_html'])}", "",
             f"[Official website]({origin}/) · [简体中文]({origin}/zh/) · [App Store]({app_store})", ""]
    full = []
    for lang, pages in articles.items():
        prefix = "/zh/" if lang == "zh-Hans" else "/"
        core = localized[lang]
        short.extend(["## " + ("简体中文" if lang == "zh-Hans" else "English"), "",
                      plain_text(core["mcp"]["lead_html"]), ""])
        if lang == "zh-Hans":
            short.extend([plain_text(core["home"]["hero_lead_html"]), "", "[中国大陆 App Store](https://apps.apple.com/cn/app/id6777620163)", ""])
        for key in ("mcp", "faq", "support", "privacy"):
            short.append(f"- [{core[key]['h1']}]({origin}{prefix}{key}/)")
        full.extend(["", "## " + core["home"]["hero_h1"], "", plain_text(core["home"]["hero_lead_html"])])
        for item in core["home"]["pillars"]:
            full.extend(["", "### " + item["title"], plain_text(item["desc"])])
        full.extend(["", f"## [{core['faq']['h1']}]({origin}{prefix}faq/)"])
        for item in core["faq"]["items"]:
            full.extend(["", "### " + item["q"], plain_text(item["a_html"])])
        for key, page in pages.items():
            url = f"{origin}{prefix}{key}/"
            if not key.startswith("mcp/tools/"):
                short.append(f"- [{page['h1']}]({url}) — {page['description']}")
            if key.startswith("mcp/tools/"):
                continue
            full.extend(["", f"## [{page['h1']}]({url})", "", plain_text(page["lead"])])
            for sec in page["sections"]:
                if key == "mcp/tools" and sec == page["sections"][0]:
                    continue
                full.extend(["", "### " + sec["heading"], "", plain_text(sec["body"])])
            for q, a in page.get("faq", []):
                full.extend(["", "**" + q + "**", a])
        for sec in core["mcp"]["workflows"]:
            full.extend(["", "### " + sec["heading"], "", plain_text(sec["body"])])
        short.append("")
    short.extend([f"[Full text]({origin}/llms-full.txt) · [Tool schemas]({origin}/mcp/tools/schema.json)", ""])
    notes = json.loads((Path(__file__).resolve().parents[1] / "content/tool-notes.json").read_text())
    full.extend(["", "## Tool directory", ""])
    for tool in catalog:
        name = tool["name"]
        note = notes[name]
        mode = "Read" if tool["annotations"]["readOnlyHint"] else "Write"
        full.append(f"- [{name}]({origin}/mcp/tools/{note['group']}/#{name}) · {mode}. {note['en']}")
    tool_dir = docs / "mcp/tools"
    schema = {"tools": [{k: t[k] for k in ("name", "inputSchema", "annotations")} for t in catalog]}
    (tool_dir / "schema.json").write_text(json.dumps(schema, ensure_ascii=False, indent=2) + "\n")
    (docs / "llms.txt").write_text("\n".join(short))
    (docs / "llms-full.txt").write_text("\n".join(short + full) + "\n")
