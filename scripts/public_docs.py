"""Build localized guides and tool families from public copy and the released tools/list."""
from __future__ import annotations

import html
import json
import re
from datetime import date
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

from editions import main_content
from site_facts import resolve_facts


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


def related_section(links: list[dict], heading: str) -> str:
    if not links:
        return ""
    rows = "".join(f'<li><a href="{html.escape(x["path"])}">{html.escape(x["title"])}</a></li>' for x in links)
    return f'<section><h2>{html.escape(heading)}</h2><ul>{rows}</ul></section>'


class TextReader(HTMLParser):
    def __init__(self):
        super().__init__()
        self.parts = []

    def handle_starttag(self, tag, attrs):
        if tag in ("p", "li", "h2", "h3", "pre", "section", "tr"):
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in ("p", "li", "pre", "h2", "h3", "tr"):
            self.parts.append("\n")
        elif tag in ("th", "td"):
            self.parts.append(" | ")

    def handle_data(self, data):
        self.parts.append(data)


def plain_text(markup: str) -> str:
    reader = TextReader()
    reader.feed(markup)
    return "\n".join(line.strip() for line in "".join(reader.parts).splitlines() if line.strip())


class MarkdownReader(HTMLParser):
    """Keep published headings, links and examples in the text representation."""

    def __init__(self, canonical):
        super().__init__()
        self.canonical = canonical
        self.parts = []
        self.href = None
        self.in_pre = False
        self.in_table_head = False
        self.header_cells = 0

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if re.fullmatch(r"h[1-6]", tag):
            self.parts.append("\n\n" + "#" * int(tag[1]) + " ")
        elif tag in ("p", "table", "ul", "ol"):
            self.parts.append("\n\n")
        elif tag == "li":
            self.parts.append("\n- ")
        elif tag == "br" or dict(attrs).get("class") == "parameter-rule":
            self.parts.append(" ")
        elif tag == "tr":
            self.parts.append("\n| ")
        elif tag == "th" and self.in_table_head:
            self.header_cells += 1
        elif tag == "thead":
            self.in_table_head = True
        elif tag == "a" and attrs.get("href"):
            self.href = urljoin(self.canonical, attrs["href"])
            self.parts.append("[")
        elif tag == "pre":
            self.in_pre = True
            self.parts.append("\n\n````\n")
        elif tag == "code" and not self.in_pre:
            self.parts.append("`")

    def handle_endtag(self, tag):
        if tag == "a" and self.href:
            href = self.href.replace("(", "%28").replace(")", "%29")
            self.parts.append(f"]({href})")
            self.href = None
        elif tag == "code" and not self.in_pre:
            self.parts.append("`")
        elif tag == "pre":
            self.parts.append("\n````\n")
            self.in_pre = False
        elif tag in ("th", "td"):
            self.parts.append(" | ")
        elif tag == "thead":
            if self.header_cells:
                self.parts.append("\n| " + "--- | " * self.header_cells)
            self.header_cells = 0
            self.in_table_head = False
        elif tag in ("p", "table", "ul", "ol") or re.fullmatch(r"h[1-6]", tag):
            self.parts.append("\n")

    def handle_data(self, data):
        if self.in_pre:
            self.parts.append(data)
        elif data.strip():
            self.parts.append(re.sub(r"\s+", " ", data))
        elif self.parts and not self.parts[-1].endswith((" ", "\n")):
            self.parts.append(" ")


def render_markdown(source: str, canonical: str) -> str:
    reader = MarkdownReader(canonical)
    reader.feed(main_content(source))
    reader.close()
    lines = [line.rstrip() for line in "".join(reader.parts).splitlines()]
    body = re.sub(r"\n{3,}", "\n\n", "\n".join(lines)).strip()
    return f"[HTML]({canonical})\n\n{body}\n"


def render_body(article: dict, faq_heading: str) -> str:
    body = sections_html(article["sections"]) + article.get("reference", "")
    if article.get("faq"):
        body += f'<section><h2>{html.escape(faq_heading)}</h2>'
        for question, answer in article["faq"]:
            body += f'<div class="faq-item"><h3>{html.escape(question)}</h3><p>{html.escape(answer)}</p></div>'
        body += "</section>"
    if article.get("availability"):
        body += f'<p class="availability">{html.escape(article["availability"])}</p>'
    return body


def comparison_rows(table: dict, mcp: dict | None) -> list[list[str]]:
    """Reuse connection facts in the overview and the individual comparison tables."""
    return [
        [mcp["label"], *(mcp["products"][name] for name in table["table_headers"][1:])]
        if row == "mcp_comparison" else row
        for row in table["table_rows"]
    ]


def schema_rows(schema: dict, tool: str, copy: dict, prefix: str = "") -> list[str]:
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
        labels = copy["labels"]
        need = labels["required" if required else "optional"]
        desc = field.get("description", "")
        if desc and "parameters" in copy:
            desc = copy["parameters"][desc]
        if tool == "search_assets" and key == "currency":
            desc = labels["currency_filter"]
        if (tool, param) in (("record_statement_dividend", "currency"), ("record_reconciliation", "dividends[].currency")):
            desc = labels["dividend_currency"]
        rules = [f'{k} = {json.dumps(v, ensure_ascii=False)}' for k, v in field.items()
                 if k not in ("type", "description", "items", "properties", "required", "enum")]
        if "enum" in field:
            rules.insert(0, " · ".join(str(x) for x in field["enum"]))
        if field.get("items", {}).get("description"):
            item_desc = field["items"]["description"]
            rules.append(copy["parameters"][item_desc] if "parameters" in copy else item_desc)
        details = html.escape(desc)
        if rules:
            details += '<div class="parameter-rule">' + html.escape(" / ".join(rules)) + "</div>"
        rows.append(f'<tr><th scope="row"><code>{html.escape(param)}</code></th>'
                    f'<td>{html.escape(dtype)}<br>{need}</td><td>{details or "—"}</td></tr>')
        rows.extend(schema_rows(field.get("items", {}), tool, copy, param + "[]."))
        if "properties" in field:
            rows.extend(schema_rows(field, tool, copy, param + "."))
    return rows


def reference_section(tool: dict, note: dict, copy: dict) -> str:
    name = tool["name"]
    write = not tool["annotations"]["readOnlyHint"]
    labels = copy["labels"]
    mode = labels["write" if write else "read"]
    result = copy["descriptions"][name]
    fields = schema_rows(tool["inputSchema"], name, copy)
    table = f'<p>{html.escape(labels["no_args"])}</p>'
    if fields:
        headings = (labels["argument"], labels["type"], labels["meaning"])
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
    label = labels["result"]
    example = json.dumps({"name": name, "arguments": note["example"]}, ensure_ascii=False, indent=2)
    return (f'<section id="{name}" class="tool"><h2><code>{name}</code></h2><p>{mode}</p>'
            f'<p>{html.escape(result)}</p><p>{label} · {key_html}</p>{table}<h3>{labels["example"]} · tools/call</h3>'
            f'<pre><code>{html.escape(example)}</code></pre></section>')


def published_releases(release: dict) -> dict:
    listed = release["published_releases"]
    by_anchor = {item["anchor"]: item for item in listed}
    by_platform = set()
    previous_date = date.max
    if len(by_anchor) != len(listed):
        raise ValueError("Duplicate changelog anchor")
    for item in listed:
        released_on = date.fromisoformat(item["date"])
        if released_on > previous_date:
            raise ValueError("Order published releases by date, newest first")
        previous_date = released_on
        for platform in item["platforms"]:
            key = (platform, item["version"])
            if key in by_platform:
                raise ValueError(f"Duplicate published version: {key}")
            by_platform.add(key)
    latest_ios = next((item["version"] for item in listed if "ios" in item["platforms"]), None)
    if latest_ios != release["ios_version"]:
        raise ValueError("The latest public iOS version must match the changelog")
    return by_anchor


def localize_release_sections(article: dict, releases: dict, lang: str) -> None:
    sections = {section["id"]: section for section in article["sections"]}
    if sections.keys() != releases.keys() or len(sections) != len(article["sections"]):
        raise ValueError(f"Changelog entries do not match the published releases for {lang}")
    article["sections"] = []
    for anchor, item in releases.items():
        platforms = article["platforms"]["+".join(item["platforms"])]
        heading = f'{item["version"]} · {item["date"]} · {platforms}'
        body = sections[anchor]["body"]
        if not plain_text(body):
            raise ValueError(f"Missing changelog text for {lang} {anchor}")
        article["sections"].append({"id": anchor, "heading": heading, "body": body})


def load_articles(content: Path, catalog: list[dict], notes: dict, release: dict, languages: list[dict], localized: dict) -> dict:
    if {t["name"] for t in catalog} != set(notes):
        raise ValueError("Reconcile editorial coverage with the released tools/list catalog")
    releases = published_releases(release)
    by_lang = {}
    for cfg in languages:
        lang = cfg["id"]
        prefix = cfg["prefix"] + "/"
        copy = localized[lang]["reference"]
        labels = copy["labels"]
        if set(copy["descriptions"]) != set(notes):
            raise ValueError(f"Incomplete tool descriptions for {lang}")
        if lang != "en" and not copy.get("parameters"):
            raise ValueError(f"Missing parameter glossary for {lang}")
        if set(copy["groups"]) != {note["group"] for note in notes.values()}:
            raise ValueError(f"Incomplete tool families for {lang}")
        core = localized[lang]
        pages = resolve_facts(json.loads((content / "articles" / f"{lang}.json").read_text()), core["site"], lang)
        localize_release_sections(pages["changelog"], releases, lang)
        group_links = []
        for group, title in copy["groups"].items():
            members = [t for t in catalog if notes[t["name"]]["group"] == group]
            if not members:
                raise ValueError(f"Empty tool family: {group}")
            page = "mcp/tools/" + group
            group_links.append(page)
            lead = labels["group_lead"].format(group=title)
            member_links = [f'<a href="#{t["name"]}"><code>{t["name"]}</code></a>' for t in members]
            sections = [{"heading": labels["tools"],
                         "body": '<ul class="tool-index">' + ''.join(f"<li>{link}</li>" for link in member_links) + "</ul>"}]
            reference = "\n".join(reference_section(t, notes[t["name"]], copy) for t in members)
            pages[page] = {
                "title": f'{title} | WorthTrail MCP',
                "h1": title, "description": lead, "lead": lead,
                "sections": sections, "reference": reference,
                "related": ["mcp/tools", "mcp", "changelog"],
            }
        index = pages["mcp/tools"]
        index["lead"] = index["lead"].replace("{version}", release["catalog_tag"].lstrip("v"))
        currencies = " · ".join(release["currencies"])
        label = labels["currencies"]
        index["sections"].append({"heading": label, "body": f"<p>{currencies}</p>"})
        rows = []
        for page in group_links:
            group = page.rsplit("/", 1)[1]
            tools = [t["name"] for t in catalog if notes[t["name"]]["group"] == group]
            dest = prefix + page + "/"
            rows.append(f'<li><a href="{dest}">{pages[page]["h1"]}</a> ({len(tools)})<br>' +
                        ", ".join(f'<a href="{dest}#{n}"><code>{n}</code></a>' for n in tools) + "</li>")
        index["sections"].insert(0, {"heading": labels["index"],
                                    "body": '<ul class="tool-index">' + "".join(rows) + "</ul>"})
        guide_copy = core["site"]
        guide_links = [
            f'<li><a href="{prefix}{route}/">{html.escape(article["h1"])}</a></li>'
            for route, article in pages.items() if route.startswith("guides/")
        ]
        pages["guides"] = {
            "type": "WebPage", "title": guide_copy["guide_title"] + " | WorthTrail",
            "h1": guide_copy["guide_title"], "description": guide_copy["guide_description"],
            "lead": html.escape(guide_copy["guide_description"]),
            "sections": [{"heading": guide_copy["guide_topics"], "body": "<ul>" + "".join(guide_links) + "</ul>"}],
            "related": ["mcp", "faq", "vs", "privacy", "support"],
        }
        for path, article in pages.items():
            if "availability" in article:
                article["availability"] = article["availability"].replace("{version}", release["catalog_tag"].lstrip("v"))
            if path.startswith("mcp/tools/"):
                verified = labels["verified"].format(version=release["catalog_tag"])
                article["lead"] += " " + verified.replace("<a>", f'<a href="{prefix}mcp/tools/#protocol">')
            links = []
            for target in article.get("related", []):
                label = pages[target]["h1"] if target in pages else core[target]["h1"]
                links.append({"path": prefix + target + "/", "title": label})
            article["related"] = links
        core["mcp"]["related"] = [
            {"path": prefix + route + "/", "title": pages[route]["h1"]}
            for route in ("mcp/tools", "guides/ai-investment-tracker", "guides/bulk-investment-transactions",
                          "guides/claude-mcp-net-worth-tracker", "guides/codex-investment-tracking")
        ] + [
            {"path": prefix + "privacy/", "title": core["privacy"]["h1"]},
            {"path": prefix + "changelog/", "title": pages["changelog"]["h1"]},
            {"path": prefix + "mcp/#security", "title": core["mcp"]["security_h2"]},
        ]
        by_lang[lang] = pages
    expected = {page for page, article in by_lang["en"].items() if not article.get("market_only")}
    for lang, pages in by_lang.items():
        shared = {page for page in pages if not pages[page].get("market_only")}
        if shared != expected:
            raise ValueError(f"Missing article translation for {lang}")
    return by_lang


def render_llms(docs, origin, localized, articles, catalog, notes, longtail, languages, store_url):
    for cfg in languages:
        lang = cfg["id"]
        prefix = cfg["prefix"] + "/"
        core = localized[lang]
        home = core["home"]
        summary = plain_text(home.get("hero_lead_html", home.get("lead", "")))
        links = []
        for key in ("faq", "vs", "support", "privacy", "mcp"):
            if key in core:
                links.append((key, core[key]["h1"], None))
        for route, article in articles.get(lang, {}).items():
            if not route.startswith("mcp/") or route == "mcp/tools":
                links.append((route, article["h1"], article))
        for item in longtail:
            if item["lang"] == lang:
                links.append((item["slug"], plain_text(item["h1"]), None))

        short = ["# WorthTrail", "", f"> {summary}", "",
                 f"[WorthTrail]({origin}{prefix}) · [App Store]({store_url(cfg)})", "",
                 f"- [llms-full.txt]({origin}{prefix}llms-full.txt)",
                 f"- [MCP schema.json]({origin}/mcp/tools/schema.json)"]
        for route, title, article in links:
            detail = f': {article["description"]}' if article else ""
            short.append(f"- [{title}]({origin}{prefix}{route}/){detail}")
        if lang == "en":
            chinese = next(cfg for cfg in languages if cfg["id"] == "zh-Hans")
            chinese_links = [
                ("home", "WorthTrail 中文首页", "不绑银行卡的净资产、投资收益、分红与 FIRE 管理工具"),
                ("faq", "常见问题（FAQ）", "隐私架构、支持资产类别、定价与本地 MCP 常见问题"),
                ("vs", "产品对比", "WorthTrail 与主流净资产及投资追踪工具对比"),
                ("mcp", "本地 MCP 文档", "在 Mac、iPhone 与 iPad 上连接 Claude Code / Codex 查询持仓与预览记账"),
                ("guides", "使用指南", "多账户持仓汇总、盈亏分析、分红追踪、定投、定期存款与 FIRE 规划指南"),
            ]
            short.extend(["", "## Chinese (简体中文)", ""])
            for route, title, detail in chinese_links:
                if route in chinese["pages"]:
                    target = "" if route == "home" else f"{route}/"
                    short.append(f'- [{title}]({origin}{chinese["prefix"]}/{target}): {detail}')
            short.extend(["", "## Other languages", ""])
            short.extend(f'- [{other["name"]}]({origin}{other["prefix"]}/llms.txt)' for other in languages if other != cfg)

        full = ["# WorthTrail", "", f"> {summary}", "",
                f"[HTML]({origin}{prefix}) · [llms.txt]({origin}{prefix}llms.txt)"]
        facts = []
        for heading, items in core.get("site", {}).get("llms_facts", []):
            facts.extend(["", f"## {heading}", "", *(f"- {item}" for item in items)])
        if facts:
            short[5:5] = [*facts, "", f'## {core["site"]["llms_docs_heading"]}']
            full.extend(facts)
        for item in home.get("pillars", []):
            full.extend(["", f"## {item['title']}", "", plain_text(item["desc"])])
        if cfg.get("landing"):
            for sec in home.get("sections", []):
                full.extend(["", f"## {sec['heading']}", "", plain_text(sec["body"])])
            for question, answer in home.get("faq", []):
                full.extend(["", f"### {question}", "", answer])
        if "faq" in core:
            full.extend(["", f"## [{core['faq']['h1']}]({origin}{prefix}faq/)"])
            for item in core["faq"]["items"]:
                full.extend(["", f"### {item['q']}", "", plain_text(item["a_html"])])
        for route, title, article in links:
            if route == "faq":
                continue
            full.extend(["", f"## [{title}]({origin}{prefix}{route}/)"])
            if route == "vs" and (mcp := core["vs"].get("mcp_comparison")):
                full.extend(["", f'### {mcp["label"]}', ""])
                for product in core["vs"]["table_headers"][1:]:
                    full.append(f'- {product}: {plain_text(mcp["products"][product])}')
            if article is None:
                continue
            full.extend(["", plain_text(article["lead"])])
            for section in article["sections"]:
                if route == "mcp/tools" and section is article["sections"][0]:
                    continue
                full.extend(["", "### " + section["heading"], "", plain_text(section["body"])])
            for question, answer in article.get("faq", []):
                full.extend(["", f"**{question}**", "", answer])
        if lang in articles:
            reference = core["reference"]
            for section in core["mcp"]["workflows"]:
                full.extend(["", "### " + section["heading"], "", plain_text(section["body"])])
            full.extend(["", f'## {reference["labels"]["directory"]}', ""])
            for group, title in reference["groups"].items():
                url = f"{origin}{prefix}mcp/tools/{group}/"
                full.extend(["", f"### [{title}]({url})", ""])
                for tool in catalog:
                    name = tool["name"]
                    if notes[name]["group"] == group:
                        mode = reference["labels"]["read" if tool["annotations"]["readOnlyHint"] else "write"]
                        full.append(f'- [{name}]({url}#{name}) · {mode}')

        out = docs / prefix.strip("/")
        for name, lines, limit in (("llms.txt", short, 10_000), ("llms-full.txt", full, 100_000)):
            content = "\n".join(lines) + "\n"
            if len(content.encode("utf-8")) > limit:
                raise ValueError(f"{prefix}{name} exceeds {limit} UTF-8 bytes")
            (out / name).write_text(content, encoding="utf-8")

    schema = {"tools": [{k: t[k] for k in ("name", "inputSchema", "annotations")} for t in catalog]}
    (docs / "mcp/tools/schema.json").write_text(json.dumps(schema, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
