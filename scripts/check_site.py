"""Validate published HTML, language clusters, local links and the tool catalog (offline)."""
import argparse
import json
import re
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from html.parser import HTMLParser
from importlib import import_module
from pathlib import Path
from struct import unpack
from unicodedata import east_asian_width
from urllib.parse import unquote, urljoin, urlsplit
from urllib.robotparser import RobotFileParser

from build_site import (
    DOCS_DIR, LANGUAGES, OG_LOCALES, RELEASE, ROOT, SITE_ORIGIN,
    SITEMAP_FILES, SITEMAP_NS, XHTML_NS,
)
from editions import main_content, utc_content_date
from site_facts import APP_STORE_URL, FACTS, SAME_AS_URLS, STOREFRONTS, offer_region, price

CRAWLERS = (
    "GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot",
    "PerplexityBot", "Google-Extended", "Googlebot", "Applebot-Extended", "Bingbot",
    "Baiduspider", "Bytespider", "Sogou web spider", "YisouSpider", "360Spider",
)
STALE_FACTS = re.compile(r"(?<!\d)(?:0[.,]99|5[.,]99|12[.,]99|24[.,]99)(?!\d)|[¥￥]\s*(?:8|38|88)(?!\d)|45\s*[+＋]")
METADATA_WIDTH = {"title": 72, "description": 165, "og:title": 72, "og:description": 165}


def invalid_json(value):
    raise ValueError(f"Invalid JSON constant {value}")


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
        self.comparison_months: list[str] = []
        self.meta: dict[str, str] = {}
        self.values: dict[str, list[str]] = defaultdict(list)
        self.headings: list[int] = []
        self.structured: list[dict] = []
        self.faq_items: list[tuple[str, str]] = []
        self.faq_question = None
        self.in_faq_item = False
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
        if tag == "div" and "faq-item" in a.get("class", "").split():
            self.in_faq_item = True
        if tag == "time" and self.in_main:
            value = a["datetime"]
            if re.fullmatch(r"\d{4}-\d{2}", value):
                self.comparison_months.append(value)
            else:
                self.updated.append(value)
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
        if (tag in ("title", "h1") or (self.in_faq_item and tag in ("h2", "h3", "p"))
                or (tag == "script" and a.get("type") == "application/ld+json")):
            self.capture = tag
            self.parts = []

    def handle_data(self, data):
        if self.capture:
            self.parts.append(data)

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False
        if tag == "div":
            self.in_faq_item = False
        if tag == self.capture:
            value = "".join(self.parts).strip()
            if tag == "script":
                self.structured.append(json.loads(value, parse_constant=invalid_json))
            elif tag in ("h2", "h3"):
                self.faq_question = value
            elif tag == "p":
                assert self.faq_question is not None
                self.faq_items.append((self.faq_question, value))
                self.faq_question = None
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


def check_facts(path, source):
    if "changelog" not in path.parts:
        match = STALE_FACTS.search(source)
        assert not match, f"{path}: outdated fact {match and match[0]}"
    assert "__FACT_" not in source and "__EDITION_MONTH__" not in source, path


def check_text_links(source, canonical, pages):
    for href in re.findall(r"\]\((https?://[^)]+)\)", source):
        if href.startswith(SITE_ORIGIN + "/"):
            dst = urlsplit(href)
            if dst.path in pages:
                assert not dst.fragment or unquote(dst.fragment) in pages[dst.path].ids, (canonical, href)
            else:
                assert (DOCS_DIR / dst.path.lstrip("/")).is_file(), (canonical, href)


def check_structured_data(graph, page, canonical, entries):
    faq = next((node for node in graph if node["@type"] == "FAQPage"), None)
    if faq:
        questions = [(item["name"], item["acceptedAnswer"]["text"]) for item in faq["mainEntity"]]
        assert questions == page.faq_items, (canonical, "FAQ schema differs from visible copy")
    assert bool(faq) == bool(page.faq_items), canonical

    crumbs = next((node for node in graph if node["@type"] == "BreadcrumbList"), None)
    cfg = next(cfg for cfg in LANGUAGES if cfg["id"] == page.lang)
    is_home = canonical == f"{SITE_ORIGIN}{cfg['prefix']}/"
    if not is_home:
        assert crumbs, canonical
    if crumbs:
        items = crumbs["itemListElement"]
        assert items[-1]["item"] == canonical, canonical
        assert all(item["position"] == index and item["name"] and item["item"] in entries
                   for index, item in enumerate(items, 1)), canonical

    app = next((node for node in graph if node["@type"] == "SoftwareApplication"), None)
    if is_home:
        assert app, canonical
    if app:
        assert app["operatingSystem"] == ", ".join(FACTS["platforms"])
        assert app["downloadUrl"] == APP_STORE_URL and app["sameAs"] == SAME_AS_URLS
        assert app["softwareVersion"] == RELEASE["ios_version"] and app["isAccessibleForFree"] is True
        assert app["featureList"] and app["screenshot"], canonical
        assert all((DOCS_DIR / urlsplit(url).path.lstrip("/")).is_file() for url in app["screenshot"]), canonical
        assert app["releaseNotes"] in entries and app["softwareHelp"]["url"] in entries, canonical
        assert app["applicationCategory"] == "FinanceApplication" and app["alternateName"]
        publisher = next(node for node in graph if node["@type"] == "Organization")
        assert app["publisher"]["@id"] == publisher["@id"] == SITE_ORIGIN + "/#publisher", canonical
        assert publisher["sameAs"] == SAME_AS_URLS
        assert publisher["contactPoint"] == {
            "@type": "ContactPoint", "contactType": "customer support",
            "email": "support@worthtrail.app", "url": SITE_ORIGIN + "/support/",
        }
        region = offer_region(page.lang)
        storefront = STOREFRONTS[region]
        for (plan, amount), offer in zip(storefront["prices"].items(), app["offers"], strict=True):
            assert offer["@id"] == f"{SITE_ORIGIN}/#offer-{region.lower()}-{plan}"
            assert offer["price"] == amount and offer["priceCurrency"] == storefront["currency"]
            assert offer["eligibleRegion"]["name"] == region
            assert offer.get("priceSpecification", {}).get("billingDuration") == FACTS["billingDurations"].get(plan)


def paid_prices(region):
    return [price(plan, region) for plan in STOREFRONTS[region]["prices"] if plan != "free"]


def check_sitemaps(pages):
    ns = {"sm": SITEMAP_NS, "xhtml": XHTML_NS}

    def lastmod(row, loc):
        values = row.findall("sm:lastmod", ns)
        assert len(values) <= 1, loc
        if not values:
            return None
        modified = values[0].text
        assert modified and utc_content_date(modified) == modified, loc
        return modified

    index = ET.parse(DOCS_DIR / "sitemap.xml").getroot()
    assert index.tag == f"{{{SITEMAP_NS}}}sitemapindex"
    children = index.findall("sm:sitemap", ns)
    assert len(index) == len(children)
    assert [child.findtext("sm:loc", namespaces=ns) for child in children] == [
        f"{SITE_ORIGIN}/{name}" for name in SITEMAP_FILES.values()
    ]
    entries, dates = {}, {}
    for name, child in zip(SITEMAP_FILES.values(), children, strict=True):
        urlset = ET.parse(DOCS_DIR / name).getroot()
        assert urlset.tag == f"{{{SITEMAP_NS}}}urlset", name
        group_dates = []
        for row in urlset:
            assert row.tag == f"{{{SITEMAP_NS}}}url", name
            loc = row.findtext("sm:loc", namespaces=ns)
            assert loc, f"Missing sitemap URL: {name}"
            assert loc not in entries, f"Duplicate sitemap entry: {loc}"
            path = urlsplit(loc).path
            assert loc == SITE_ORIGIN + path and path in pages, loc
            assert SITEMAP_FILES.get(pages[path].lang, SITEMAP_FILES[None]) == name, loc
            links = row.findall("xhtml:link", ns)
            assert all(link.get("rel") == "alternate" for link in links), loc
            entries[loc] = {link.attrib["hreflang"]: link.attrib["href"] for link in links}
            assert len(entries[loc]) == len(links), f"Duplicate sitemap alternate: {loc}"
            dates[loc] = lastmod(row, loc)
            if dates[loc]:
                group_dates.append(dates[loc])
        assert lastmod(child, name) == max(group_dates, default=None), name
    assert set(entries) == {SITE_ORIGIN + route for route in pages}, "Sitemap and emitted routes differ"
    return entries, dates


def check(strict: bool = False):
    html5 = import_module("html5lib").HTMLParser(strict=True) if strict else None
    assert APP_STORE_URL in SAME_AS_URLS and len(SAME_AS_URLS) == len(set(SAME_AS_URLS))
    for url in SAME_AS_URLS:
        profile = urlsplit(url)
        assert profile.scheme == "https" and profile.hostname and profile.username is None, url
    pages = {}
    for path in sorted(DOCS_DIR.rglob("index.html")):
        route = "/" + path.relative_to(DOCS_DIR).as_posix().removesuffix("index.html")
        source = path.read_text()
        check_facts(path, source)
        if html5:
            html5.parse(source)
        pages[route] = Page(source)
    entries, dates = check_sitemaps(pages)
    robot_source = (DOCS_DIR / "robots.txt").read_text(encoding="utf-8")
    robots = RobotFileParser()
    robots.parse(robot_source.splitlines())
    assert robots.site_maps() == [SITE_ORIGIN + "/sitemap.xml"]
    robot_groups = robot_source.strip().split("\n\n")
    assert all(f"User-agent: {bot}\nAllow: /" in robot_groups for bot in ("*", *CRAWLERS))
    metadata = defaultdict(Counter)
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
        for key, limit in METADATA_WIDTH.items():
            value = page.values[key][0] if key == "title" else page.meta[key]
            width = sum(2 if east_asian_width(char) in ("W", "F") else 1 for char in value)
            assert 0 < width <= limit, (route, key, width)
            metadata[key][value] += 1
        assert len(page.ids) == len(set(page.ids)), route
        assert not any("noindex" in page.meta.get(k, "").lower() for k in ("robots", "googlebot", "bingbot")), route
        assert all(robots.can_fetch(bot, canonical) for bot in CRAWLERS), route
        assert page.meta["og:url"] == canonical and all(page.meta.get(k) for k in (
            "description", "og:title", "og:description", "og:type", "og:image", "twitter:card",
            "twitter:title", "twitter:description", "twitter:image")), route
        assert page.meta["og:image:type"] == "image/png", route
        assert page.meta["og:locale"] == OG_LOCALES[page.lang], route
        for name in ("title", "description", "image"):
            assert page.meta[f"og:{name}"] == page.meta[f"twitter:{name}"], route
        assert (page.meta["og:image:width"], page.meta["og:image:height"]) == ("1200", "630"), route
        assert len(page.structured) == 1 and page.structured[0]["@context"] == "https://schema.org", route
        graph = page.structured[0]["@graph"]
        check_structured_data(graph, page, canonical, entries)
        assert any(n.get("@id") == canonical + "#page" for n in graph), route
        modified = dates[canonical]
        assert page.updated == ([modified] if modified else []), route
        cfg = next(cfg for cfg in LANGUAGES if cfg["id"] == page.lang)
        page_key = route.removeprefix(cfg["prefix"])
        if page_key == "/" and not cfg.get("landing"):
            source = (DOCS_DIR / route.lstrip("/") / "index.html").read_text(encoding="utf-8")
            assert f"WorthTrail {RELEASE['ios_version']} (iOS)" in main_content(source), route
        if page_key.startswith("/vs/"):
            assert page.comparison_months == ([modified[:7]] if modified else []), route
        for node in graph:
            if node["@type"] in ("Article", "TechArticle", "FAQPage", "WebPage"):
                if modified is None:
                    assert "dateModified" not in node, route
                else:
                    assert node["dateModified"] == modified, route
                if "datePublished" in node:
                    published = node["datePublished"]
                    assert published and utc_content_date(published) == published, route
                    assert not modified or published <= modified, route
        markdown_url = canonical + "index.md"
        assert page.markdown == [markdown_url], route
        markdown = (DOCS_DIR / route.lstrip("/") / "index.md").read_text(encoding="utf-8")
        check_facts(Path(route) / "index.md", markdown)
        check_text_links(markdown, canonical, pages)
        assert f"[HTML]({canonical})" in markdown and f'# {page.values["h1"][0]}' in markdown, route
        assert not modified or modified in markdown, route
        if page.lang != "zh-Hans":
            assert not any(amount in markdown for amount in paid_prices("CN")), route
        if page.lang.startswith("zh-"):
            assert not any(amount in markdown for amount in paid_prices("US")), route
        if route in ("/zh/", "/zh/faq/", "/zh/vs/"):
            assert all(amount in markdown for amount in paid_prices("CN")), route
        for url in [*page.links, *page.assets, page.meta["og:image"], page.meta["twitter:image"]]:
            dst = urlsplit(urljoin(canonical, url))
            if dst.scheme not in ("http", "https"):
                continue
            if dst.netloc != urlsplit(SITE_ORIGIN).netloc:
                external.add(url)
                continue
            assert dst.scheme == "https", (route, url)
            count += 1
            if dst.path in pages:
                if url in page.links:
                    edges[route].add(dst.path)
                assert not dst.fragment or unquote(dst.fragment) in pages[dst.path].ids, (route, url)
            else:
                assert (DOCS_DIR / unquote(dst.path.lstrip("/"))).is_file(), (route, url)
    for key, counts in metadata.items():
        assert len(counts) == len(pages), (key, [value for value, count in counts.items() if count > 1])
    redirect_lines = (DOCS_DIR / "_redirects").read_text().splitlines()[1:]
    redirects = {}
    for line in redirect_lines:
        alias, target, status = line.split()
        assert status == "308" and alias not in pages and target in pages and alias not in redirects, line
        redirects[alias] = target
    for route in pages.keys() - {"/"}:
        assert redirects[route.rstrip("/")] == redirects[route + "index.html"] == route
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
            check_facts(index, body)
            check_text_links(body, index, pages)
            if cfg["id"] == "zh-Hans":
                assert all(amount in body for amount in paid_prices("CN")), index
    english_index = (DOCS_DIR / "llms.txt").read_text(encoding="utf-8")
    assert all(SITE_ORIGIN + cfg["prefix"] + "/llms.txt)" in english_index for cfg in LANGUAGES[1:])
    english_docs, chinese_section = english_index.split("\n## Chinese (简体中文)\n", 1)
    assert english_docs.rsplit("\n## ", 1)[-1].startswith("Documentation\n")
    chinese_section, _ = chinese_section.split("\n## Other languages\n", 1)
    chinese_links = re.findall(r"^- \[[^\]]+\]\(https://worthtrail\.app(/zh/[^)]*)\): .+$", chinese_section, re.M)
    assert chinese_links == ["/zh/", "/zh/faq/", "/zh/vs/", "/zh/mcp/", "/zh/guides/"]
    for tool in catalog:
        name = tool["name"]
        note = notes[name]
        for cfg in full_languages:
            route = f'{cfg["prefix"]}/mcp/tools/{note["group"]}/'
            assert name in pages[route].ids, (route, name)
        schema = tool["inputSchema"]
        example = note["example"]
        assert set(schema.get("required", [])) <= example.keys() <= schema["properties"].keys(), name
    print(f"{len(pages)} reachable routes and JSON-LD blocks, {count} local links/assets, "
          f"{len(redirects)} permanent redirects, {len(catalog)} documented tools. "
          "Facts, FAQ parity, metadata, crawlers, sitemap and LLM links OK.")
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
