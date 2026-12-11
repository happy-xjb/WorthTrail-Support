"""Validate published HTML, language clusters, local links and the tool catalog (offline)."""
import argparse
from datetime import date
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from html.parser import HTMLParser
from importlib import import_module
from pathlib import Path
from struct import unpack
from urllib.parse import unquote, urljoin, urlsplit
from urllib.robotparser import RobotFileParser

from build_site import DOCS_DIR, LANGUAGES, ROOT, SITE_ORIGIN


class Page(HTMLParser):
    def __init__(self, source: str):
        super().__init__()
        self.lang = ""
        self.links: list[str] = []
        self.language_links: dict[str, list[str]] = defaultdict(list)
        self.in_main = False
        self.content_links: list[str] = []
        self.assets: list[str] = []
        self.ids: list[str] = []
        self.canonicals: list[str] = []
        self.alternates: dict[str, str] = {}
        self.markdown: list[str] = []
        self.updated: list[str] = []
        self.meta: dict[str, str] = {}
        self.values: dict[str, list[str]] = defaultdict(list)
        self.headings: list[int] = []
        self.structured: list[dict] = []
        self.capture = ""
        self.parts: list[str] = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang", "")
        if "id" in a:
            self.ids.append(a["id"])
        if tag == "main":
            self.in_main = True
        if tag == "time" and self.in_main:
            self.updated.append(a["datetime"])
        if tag == "a":
            href = a.get("href", "")
            self.links.append(href)
            if "data-site-language" in a:
                self.language_links[a["data-site-language"]].append(href)
            if self.in_main:
                self.content_links.append(href)
        if tag == "img":
            assert a.get("alt"), f"Missing image alt: {a.get('src')}"
            self.assets.append(a["src"])
        if tag == "script" and "src" in a:
            self.assets.append(a["src"])
        if tag == "link":
            if a.get("rel") == "canonical":
                self.canonicals.append(a["href"])
            elif "hreflang" in a:
                assert a["hreflang"] not in self.alternates, "Duplicate hreflang"
                self.alternates[a["hreflang"]] = a["href"]
            elif a.get("rel") == "alternate" and a.get("type") == "text/markdown":
                self.markdown.append(a["href"])
            elif "href" in a:
                self.assets.append(a["href"])
        if tag == "meta":
            self.meta[a.get("name") or a.get("property")] = a.get("content", "")
        if re.fullmatch("h[1-6]", tag):
            self.headings.append(int(tag[1]))
        if tag in ("title", "h1") or (tag == "script" and a.get("type") == "application/ld+json"):
            self.capture = tag
            self.parts = []

    def handle_data(self, data):
        if self.capture:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        if tag == self.capture:
            value = "".join(self.parts).strip()
            if tag == "script":
                self.structured.append(json.loads(value))
            else:
                self.values[tag].append(value)
            self.capture = ""


def check_examples(catalog: list[dict], notes: dict):
    validate = import_module("jsonschema").Draft202012Validator
    schemas = {t["name"]: t["inputSchema"] for t in catalog}
    for name, schema in schemas.items():
        validate.check_schema(schema)
        arguments = notes[name]["example"]
        validate(schema).validate(arguments)
        if name == "record_batch_transactions":
            for row in arguments["items"]:
                row_args = dict(row)
                child = "record_" + row_args.pop("type")
                validate(schemas[child]).validate(row_args)


def check(strict: bool = False):
    html5 = import_module("html5lib").HTMLParser(strict=True) if strict else None
    pages = {}
    for path in sorted(DOCS_DIR.rglob("index.html")):
        route = "/" + path.relative_to(DOCS_DIR).as_posix().removesuffix("index.html")
        source = path.read_text()
        if html5:
            html5.parse(source)
        pages[route] = Page(source)
    sitemap = ET.parse(DOCS_DIR / "sitemap.xml")
    entries = {row.findtext("{*}loc"): {alt.attrib["hreflang"]: alt.attrib["href"] for alt in row.findall("{*}link")}
               for row in sitemap.findall("{*}url")}
    dates = {row.findtext("{*}loc"): row.findtext("{*}lastmod") for row in sitemap.findall("{*}url")}
    assert len(entries) == len(sitemap.findall("{*}url")), "Duplicate sitemap entries"
    assert set(entries) == {SITE_ORIGIN + route for route in pages}, "Sitemap and emitted routes differ"
    robots = RobotFileParser()
    robots.parse((DOCS_DIR / "robots.txt").read_text().splitlines())
    assert robots.site_maps() == [SITE_ORIGIN + "/sitemap.xml"]
    titles: Counter[str] = Counter()
    descriptions: Counter[str] = Counter()
    edges = defaultdict(set)
    external = set()
    count = 0
    for route, page in pages.items():
        canonical = SITE_ORIGIN + route
        assert page.canonicals == [canonical], route
        assert page.alternates == entries[canonical], route
        assert page.alternates[page.lang] == canonical, route
        assert page.alternates.get("x-default") == page.alternates.get("en"), route
        assert set(page.language_links) == page.alternates.keys() - {"x-default"}, route
        for lang, url in page.alternates.items():
            path = urlsplit(url).path
            alt = pages[path]
            assert alt.alternates == page.alternates and lang in ("x-default", alt.lang), route
            if lang != "x-default":
                href = "/?lang=en" if path == "/" else path
                assert page.language_links[lang] == [href, href], (route, lang)
        assert len(page.values["title"]) == len(page.values["h1"]) == 1, route
        assert page.values["title"][0] and page.values["h1"][0], route
        assert page.headings[0] == 1 and all(b <= a+1 for a,b in zip(page.headings,page.headings[1:])), route
        titles[page.values["title"][0]] += 1
        descriptions[page.meta["description"]] += 1
        assert len(page.ids) == len(set(page.ids)), route
        assert not any("noindex" in page.meta.get(k, "").lower() for k in ("robots", "googlebot", "bingbot")), route
        assert all(robots.can_fetch(bot, canonical) for bot in ("Googlebot", "Bingbot", "OAI-SearchBot")), route
        assert page.meta["og:url"] == canonical and all(page.meta.get(k) for k in (
            "description", "og:title", "og:description", "og:type", "og:image", "twitter:card",
            "twitter:title", "twitter:description", "twitter:image")), route
        assert page.meta["og:image:type"] == "image/png", route
        assert (page.meta["og:image:width"], page.meta["og:image:height"]) == ("1200", "630"), route
        assert len(page.structured) == 1 and page.structured[0]["@context"] == "https://schema.org", route
        graph = page.structured[0]["@graph"]
        assert any(n.get("@id") == canonical + "#page" for n in graph), route
        assert page.updated == [dates[canonical]], route
        modified = date.fromisoformat(dates[canonical])
        for node in graph:
            if node["@type"] in ("Article", "TechArticle", "FAQPage", "WebPage"):
                assert node["dateModified"] == modified.isoformat(), route
                assert date.fromisoformat(node["datePublished"]) <= modified, route
        markdown_url = canonical + "index.md"
        assert page.markdown == [markdown_url], route
        markdown = (DOCS_DIR / route.lstrip("/") / "index.md").read_text(encoding="utf-8")
        assert f"[HTML]({canonical})" in markdown and f'# {page.values["h1"][0]}' in markdown, route
        assert page.updated[0] in markdown, route
        for url in [*page.links, *page.assets, page.meta["og:image"], page.meta["twitter:image"]]:
            dst = urlsplit(urljoin(canonical, url))
            if dst.scheme not in ("http", "https"):
                continue
            if dst.netloc != urlsplit(SITE_ORIGIN).netloc:
                external.add(url)
                continue
            count += 1
            if dst.path in pages:
                if url in page.links:
                    edges[route].add(dst.path)
                assert not dst.fragment or unquote(dst.fragment) in pages[dst.path].ids, (route, url)
            else:
                assert (DOCS_DIR / unquote(dst.path.lstrip("/"))).is_file(), (route, url)
    assert titles and max(titles.values()) == 1, [t for t,n in titles.items() if n>1]
    assert descriptions and max(descriptions.values()) == 1, [d for d,n in descriptions.items() if n>1]
    seen = set()
    todo = ["/"]
    while todo:
        route = todo.pop()
        if route not in seen:
            seen.add(route)
            todo.extend(edges[route] - seen)
    assert seen == set(pages), f"Unreachable pages: {set(pages)-seen}"
    catalog = json.loads((ROOT / "content/mcp-tools.json").read_text())
    assert json.loads((DOCS_DIR / "mcp/tools/schema.json").read_text()) == {"tools": catalog}
    notes = json.loads((ROOT / "content/tool-notes.json").read_text())
    if strict:
        check_examples(catalog, notes)
    image = (DOCS_DIR / "assets/share.png").read_bytes()
    assert image.startswith(b"\x89PNG\r\n\x1a\n") and unpack(">II", image[16:24]) == (1200, 630)
    markdown_routes = {"/" + p.relative_to(DOCS_DIR).as_posix().removesuffix("index.md")
                       for p in DOCS_DIR.rglob("index.md")}
    assert markdown_routes == set(pages), "Markdown and HTML routes differ"
    full_languages = [cfg for cfg in LANGUAGES if not cfg.get("landing")]
    for cfg in LANGUAGES:
        prefix = cfg["prefix"]
        if not cfg.get("landing"):
            for route, local in pages.items():
                if local.lang != cfg["html_lang"] or not route.removeprefix(prefix).startswith(("/guides/", "/mcp/", "/changelog/")):
                    continue
                if not route.removeprefix(prefix).startswith("/guides/"):
                    assert set(local.alternates) == {c["hreflang"] for c in full_languages} | {"x-default"}, route
                for link in local.content_links:
                    if link.startswith("/") and not urlsplit(link).path.endswith("/schema.json"):
                        assert pages[urlsplit(link).path].lang == cfg["html_lang"], (route, link)
        else:
            assert pages[f"{prefix}/"].lang == cfg["html_lang"]
        for name, limit in (("llms.txt", 10_000), ("llms-full.txt", 100_000)):
            index = DOCS_DIR / prefix.lstrip("/") / name
            assert 0 < index.stat().st_size <= limit, index
            body = index.read_text(encoding="utf-8")
            for href in re.findall(r"\]\((https?://[^)]+)\)", body):
                if href.startswith(SITE_ORIGIN + "/"):
                    path = urlsplit(href).path
                    assert path in pages or (DOCS_DIR / path.lstrip("/")).is_file(), (index, href)
    english_index = (DOCS_DIR / "llms.txt").read_text(encoding="utf-8")
    assert all(SITE_ORIGIN + cfg["prefix"] + "/llms.txt)" in english_index for cfg in LANGUAGES[1:])
    for tool in catalog:
        name = tool["name"]
        note = notes[name]
        for cfg in full_languages:
            route = f'{cfg["prefix"]}/mcp/tools/{note["group"]}/'
            assert name in pages[route].ids, (route, name)
        schema = tool["inputSchema"]
        example = note["example"]
        assert set(schema.get("required", [])) <= example.keys() <= schema["properties"].keys(), name
    print(f"{len(pages)} reachable routes, {count} local links/assets, {len(catalog)} documented tools, "
          f"{len(external)} external destinations. Titles, descriptions, alternates, robots, JSON-LD and sitemap OK.")
    return pages, external


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--strict", action="store_true", help="Validate HTML5 and complete example schemas (html5lib and jsonschema)")
    parser.add_argument("--inventory", type=Path, help="Write a report of actual page metadata and internal routes")
    parser.add_argument("--external", type=Path, help="Write external destinations for online checks")
    args = parser.parse_args()
    pages, external = check(strict=args.strict)
    if args.inventory:
        topics = json.loads((ROOT / "maintenance/page-intents.json").read_text())
        prefixes = {cfg["id"]: cfg["prefix"] for cfg in LANGUAGES}
        inventory = []
        for route, p in pages.items():
            key = route.removeprefix(prefixes[p.lang]).strip("/") or "home"
            intent, feature = topics[key]
            inventory.append({"url": SITE_ORIGIN + route, "language": p.lang, "title": p.values["title"][0],
                              "h1": p.values["h1"][0], "description": p.meta["description"],
                              "search_intent": intent, "product_capability": feature,
                              "content_links": sorted({u for u in p.content_links if u.startswith("/")})})
        args.inventory.write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + "\n")
    if args.external:
        args.external.write_text("\n".join(sorted(external)) + "\n")
