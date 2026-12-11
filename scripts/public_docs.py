"""Build localized guides and tool families from public copy and the released tools/list."""
from __future__ import annotations

import html
import json
from html.parser import HTMLParser
from pathlib import Path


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


def render_body(article: dict, faq_heading: str) -> str:
    body = sections_html(article["sections"]) + article.get("reference", "")
    if article.get("faq"):
        body += f'<section><h2>{html.escape(faq_heading)}</h2>'
        for question, answer in article["faq"]:
            body += f'<h3>{html.escape(question)}</h3><p>{html.escape(answer)}</p>'
        body += "</section>"
    if article.get("availability"):
        body += f'<p class="availability">{html.escape(article["availability"])}</p>'
    return body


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


def load_articles(content: Path, catalog: list[dict], release: dict, languages: list[dict], localized: dict) -> dict:
    notes = json.loads((content / "tool-notes.json").read_text())
    if {t["name"] for t in catalog} != set(notes):
        raise ValueError("Reconcile editorial coverage with the released tools/list catalog")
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
        pages = json.loads((content / "articles" / f"{lang}.json").read_text())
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
                "title": f'{title} | WorthTrail · {labels["directory"]}',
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
        core = localized[lang]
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
    for lang, pages in by_lang.items():
        if pages.keys() != by_lang["en"].keys():
            raise ValueError(f"Missing article translation for {lang}")
    return by_lang


def render_llms(docs, origin, app_store, localized, articles, catalog, languages):
    short = ["# WorthTrail", "", f"> {plain_text(localized['en']['home']['hero_lead_html'])}", "",
             f"[Official website]({origin}/) · [简体中文]({origin}/zh/) · [App Store]({app_store})", ""]
    full = []
    for cfg in languages:
        lang = cfg["id"]
        pages = articles[lang]
        prefix = cfg["prefix"] + "/"
        core = localized[lang]
        short.extend(["## " + cfg["name"], "",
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
        full.append(f"- [{name}]({origin}/mcp/tools/{note['group']}/#{name}) · {mode}. {localized['en']['reference']['descriptions'][name]}")
    tool_dir = docs / "mcp/tools"
    schema = {"tools": [{k: t[k] for k in ("name", "inputSchema", "annotations")} for t in catalog]}
    (tool_dir / "schema.json").write_text(json.dumps(schema, ensure_ascii=False, indent=2) + "\n")
    (docs / "llms.txt").write_text("\n".join(short))
    (docs / "llms-full.txt").write_text("\n".join(short + full) + "\n")
