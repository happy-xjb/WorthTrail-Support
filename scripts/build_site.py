"""Static site generator for worthtrail.app.

Zero external dependencies. Reads content/<lang>.json and writes static HTML
pages, robots.txt, and sitemap.xml into docs/.
"""

from __future__ import annotations

import html
import json
import pathlib
import sys
import urllib.parse

from public_docs import (
    breadcrumb_html,
    load_articles,
    plain_text,
    related_section,
    render_body,
    render_llms,
    sections_html,
)

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
LONGTAIL_FILE = CONTENT_DIR / "longtail.json"
DOCS_DIR = ROOT / "docs"
SITE_ORIGIN = "https://worthtrail.app"
APP_STORE_URL = "https://apps.apple.com/app/id6777620163"
SUPPORT_EMAIL = "support@worthtrail.app"
RELEASE = json.loads((CONTENT_DIR / "release.json").read_text())
PRODUCT_ID = SITE_ORIGIN + "/#application"
PUBLISHER_ID = SITE_ORIGIN + "/#publisher"

LANGUAGES = [
    {"id": "en", "prefix": "", "hreflang": "en", "html_lang": "en", "name": "English", "short": "EN", "screen": "en"},
    {"id": "zh-Hans", "prefix": "/zh", "hreflang": "zh-Hans", "html_lang": "zh-Hans", "name": "简体中文", "short": "简中", "screen": "zh"},
    {"id": "zh-Hant", "prefix": "/zh-hant", "hreflang": "zh-Hant", "html_lang": "zh-Hant", "name": "繁體中文", "short": "繁中", "screen": "zh-hant"},
    {"id": "de", "prefix": "/de", "hreflang": "de", "html_lang": "de", "name": "Deutsch", "short": "DE", "screen": "de"},
    {"id": "fr", "prefix": "/fr", "hreflang": "fr", "html_lang": "fr", "name": "Français", "short": "FR", "screen": "fr"},
    {"id": "es", "prefix": "/es", "hreflang": "es", "html_lang": "es", "name": "Español", "short": "ES", "screen": "es"},
    {"id": "it", "prefix": "/it", "hreflang": "it", "html_lang": "it", "name": "Italiano", "short": "IT", "screen": "it"},
    {"id": "pt-PT", "prefix": "/pt-pt", "hreflang": "pt-PT", "html_lang": "pt-PT", "name": "Português", "short": "PT", "screen": "pt-pt"},
    {"id": "nl", "prefix": "/nl", "hreflang": "nl", "html_lang": "nl", "name": "Nederlands", "short": "NL", "screen": "nl"},
    {"id": "sv", "prefix": "/sv", "hreflang": "sv", "html_lang": "sv", "name": "Svenska", "short": "SV", "screen": "sv"},
    {"id": "da", "prefix": "/da", "hreflang": "da", "html_lang": "da", "name": "Dansk", "short": "DA", "screen": "da"},
    {"id": "no", "prefix": "/no", "hreflang": "no", "html_lang": "no", "name": "Norsk", "short": "NO", "screen": "no"},
    {"id": "fi", "prefix": "/fi", "hreflang": "fi", "html_lang": "fi", "name": "Suomi", "short": "FI", "screen": "fi"},
    {"id": "ru", "prefix": "/ru", "hreflang": "ru", "html_lang": "ru", "name": "Русский", "short": "RU", "screen": "ru"},
]

PAGES = ["home", "faq", "vs", "mcp", "support", "privacy"]


def e(text: str) -> str:
    return html.escape(str(text), quote=True)


def page_path(lang_cfg: dict, page: str) -> str:
    prefix = lang_cfg["prefix"]
    if page == "home":
        return f"{prefix}/" if prefix else "/"
    return f"{prefix}/{page}/"


def store_url(cfg: dict) -> str:
    if cfg["id"] == "zh-Hans":
        return "https://apps.apple.com/cn/app/id6777620163"
    return APP_STORE_URL


def page_url(lang_cfg: dict, page: str) -> str:
    return f"{SITE_ORIGIN}{page_path(lang_cfg, page)}"


def output_file(lang_cfg: dict, page: str) -> pathlib.Path:
    rel = page_path(lang_cfg, page).lstrip("/")
    return DOCS_DIR / rel / "index.html" if rel else DOCS_DIR / "index.html"


def translations(page: str) -> list[dict]:
    return LANGUAGES[:1] if page.startswith("vs/") else LANGUAGES


def alternates(page: str) -> dict[str, str]:
    result = {c["hreflang"]: page_url(c, page) for c in translations(page)}
    result["x-default"] = page_url(LANGUAGES[0], page)
    return result


def render_hreflangs(page: str) -> str:
    return "\n".join(f'  <link rel="alternate" hreflang="{lang}" href="{url}">'
                     for lang, url in alternates(page).items())


def render_header(lang_cfg: dict, data: dict, current_page: str) -> str:
    nav = data["nav"]

    def nav_link(page: str, label: str) -> str:
        cur = ' aria-current="page"' if current_page == page else ""
        return f'<a href="{page_path(lang_cfg, page)}"{cur}>{e(label)}</a>'

    desktop_langs = []
    mobile_langs = []
    for cfg in translations(current_page):
        is_cur = ' aria-current="true"' if cfg["id"] == lang_cfg["id"] else ""
        href = page_path(cfg, current_page)
        if href == "/":
            href = "/?lang=en"
        attrs = f'href="{href}" data-site-language="{cfg["id"]}"{is_cur}'
        desktop_langs.append(
            f'            <a {attrs}><span>{e(cfg["name"])}</span><span class="lang-code">{e(cfg["short"])}</span></a>'
        )
        mobile_langs.append(
            f'              <a {attrs}>{e(cfg["name"])}</a>'
        )

    return f"""  <header class="site-header">
    <div class="nav-wrap">
      <a class="brand" href="{page_path(lang_cfg, 'home')}">
        <img src="/assets/icon-192.png" alt="{e(nav['brand_alt'])}" width="28" height="28">
        <span>WorthTrail</span>
      </a>
      <nav class="nav-links" aria-label="{e(nav['aria_label'])}">
        {nav_link('home', nav['overview'])}
        {nav_link('faq', nav['faq'])}
        {nav_link('vs', nav['compare'])}
        {nav_link('mcp', nav['mcp'])}
        {nav_link('support', nav['support'])}
        {nav_link('privacy', nav['privacy'])}
        <details class="lang-menu">
          <summary aria-label="{e(nav['language_label'])}">{e(lang_cfg['short'])} &#9662;</summary>
          <div class="lang-menu-panel">
{chr(10).join(desktop_langs)}
          </div>
        </details>
        <a class="nav-cta" href="{store_url(lang_cfg)}" rel="noopener">App Store</a>
      </nav>
      <details class="mobile-nav">
        <summary>{e(nav['menu'])}</summary>
        <div class="mobile-menu-panel">
          {nav_link('home', nav['overview'])}
          {nav_link('faq', nav['faq_long'])}
          {nav_link('vs', nav['compare_long'])}
          {nav_link('mcp', nav['mcp_long'])}
          {nav_link('support', nav['support'])}
          {nav_link('privacy', nav['privacy_long'])}
          <details class="mobile-lang">
            <summary>{e(nav['language_label'])} · {e(lang_cfg['name'])}</summary>
            <div class="mobile-lang-grid">
{chr(10).join(mobile_langs)}
            </div>
          </details>
          <a class="btn btn-primary" href="{store_url(lang_cfg)}" rel="noopener">{e(nav['download_cta'])}</a>
        </div>
      </details>
    </div>
  </header>"""


def render_footer(lang_cfg: dict, data: dict, current_page: str) -> str:
    nav = data["nav"]
    links = [f'<a href="{store_url(lang_cfg)}" rel="noopener">App Store</a>']
    if lang_cfg["id"] == "en":
        links.append('<a lang="zh-Hans" href="https://apps.apple.com/cn/app/id6777620163">App Store（中国大陆）</a>')
    for page, key in [
        ("home", "overview"),
        ("faq", "faq"),
        ("vs", "compare"),
        ("mcp", "mcp"),
        ("privacy", "privacy_long"),
        ("support", "support"),
    ]:
        if page != current_page:
            links.append(f'<a href="{page_path(lang_cfg, page)}">{e(nav[key])}</a>')
    labels = data["reference"]["labels"]
    for route, label in (("mcp/tools", labels["directory"]), ("changelog", labels["release"])):
        if route != current_page:
            links.append(f'<a href="{page_path(lang_cfg, route)}">{e(label)}</a>')
    links.append(f'<a href="mailto:{SUPPORT_EMAIL}">{SUPPORT_EMAIL}</a>')

    return f"""  <footer class="site-footer">
    <div class="container">
      <div class="footer-links">
        {(chr(10) + '        ').join(links)}
      </div>
      <p class="disclaimer">{e(data['footer']['disclaimer'])}</p>
    </div>
  </footer>"""


def render_head(
    lang_cfg: dict,
    page: str,
    title: str,
    description: str,
    og_title: str | None = None,
    og_description: str | None = None,
    og_image: str | None = None,
    json_ld: dict | None = None,
) -> str:
    canonical = page_url(lang_cfg, page)
    image = og_image or f"{SITE_ORIGIN}/assets/screens/{lang_cfg['screen']}-overview.webp"
    og_block = f"""
  <meta property="og:type" content="{'article' if page == 'mcp' or '/' in page or page == 'changelog' else 'website'}">
  <meta property="og:site_name" content="WorthTrail">
  <meta property="og:title" content="{e(og_title or title)}">
  <meta property="og:description" content="{e(og_description or description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{e(image)}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(og_title or title)}">
  <meta name="twitter:description" content="{e(og_description or description)}">
  <meta name="twitter:image" content="{e(image)}">"""
    graph = json_ld.get("@graph", [json_ld]) if json_ld else []
    for entity in graph:
        entity.pop("@context", None)
    web = next((node for node in graph if node["@type"] in ("WebPage", "FAQPage")), None)
    faq = next((node for node in graph if node["@type"] == "FAQPage"), None)
    if faq is not None and web is not faq and web is not None:
        web["@type"] = "FAQPage"
        web["mainEntity"] = faq["mainEntity"]
        graph.remove(faq)
    if web is None:
        web = {"@type": "WebPage"}
        graph.append(web)
    web.update({"@id": canonical + "#page", "url": canonical, "name": title,
                "description": description, "inLanguage": lang_cfg["html_lang"],
                "isPartOf": {"@id": SITE_ORIGIN + "/#website"}, "about": {"@id": PRODUCT_ID}})
    for node in graph:
        if node["@type"] in ("TechArticle", "Article"):
            node.update({"@id": canonical + "#article", "mainEntityOfPage": {"@id": web["@id"]},
                         "author": {"@id": PUBLISHER_ID}, "about": {"@id": PRODUCT_ID}})
        if node["@type"] == "BreadcrumbList":
            node["@id"] = canonical + "#breadcrumbs"
            web["breadcrumb"] = {"@id": node["@id"]}
    ld_json = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=2)
    ld_block = '\n  <script type="application/ld+json">' + ld_json.replace("<", "\\u003c") + "</script>"
    language_script_attrs = "" if canonical == SITE_ORIGIN + "/" else " defer"

    return f"""<!DOCTYPE html>
<html lang="{lang_cfg['html_lang']}">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{canonical}">
{render_hreflangs(page)}
  <script src="/assets/site-language.js"{language_script_attrs}></script>
  <link rel="icon" type="image/png" href="/assets/icon-192.png">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">{og_block}
  <link rel="stylesheet" href="/assets/style.css">{ld_block}
</head>"""


def render_home(lang_cfg: dict, data: dict) -> str:
    h = data["home"]
    sc = lang_cfg["screen"]
    overview_img = f"{SITE_ORIGIN}/assets/screens/{sc}-overview.webp"

    feature_list = [
        f"{item['title']}: {item['desc']}" for item in h["pillars"]
    ] + [
        f"{item['title']}: {item['desc']}" for item in h["screens"]
    ]

    json_ld = {
        "@context": "https://schema.org",
        "@graph": [
            {
                "@type": "SoftwareApplication",
                "@id": PRODUCT_ID,
                **({"alternateName": RELEASE["names"][lang_cfg["id"]]} if lang_cfg["id"] in RELEASE["names"] else {}),
                "softwareVersion": RELEASE["ios_version"],
                "publisher": {"@id": PUBLISHER_ID},
                "name": "WorthTrail",
                "inLanguage": lang_cfg["html_lang"],
                "applicationCategory": "FinanceApplication",
                "operatingSystem": "iOS 17+, iPadOS 17+, macOS 14+",
                "url": SITE_ORIGIN + "/",
                "downloadUrl": store_url(lang_cfg),
                "installUrl": store_url(lang_cfg),
                "softwareHelp": {
                    "@type": "CreativeWork",
                    "url": page_url(lang_cfg, "support"),
                },
                "sameAs": [APP_STORE_URL],
                "image": overview_img,
                "screenshot": [
                    f"{SITE_ORIGIN}/assets/screens/{sc}-overview.webp",
                    f"{SITE_ORIGIN}/assets/screens/{sc}-returns.webp",
                    f"{SITE_ORIGIN}/assets/screens/{sc}-dividends.webp",
                    f"{SITE_ORIGIN}/assets/screens/{sc}-composition.webp",
                    f"{SITE_ORIGIN}/assets/screens/{sc}-ai.webp",
                ],
                "description": h["meta_description"],
                "featureList": feature_list,
                "offers": {"@type": "Offer", "name": h["offers"][0], "price": "0", "priceCurrency": h["offer_currency"]},
            },
            {"@type": "WebSite", "@id": SITE_ORIGIN + "/#website", "name": "WorthTrail",
             "url": SITE_ORIGIN + "/", "publisher": {"@id": PUBLISHER_ID}},
            {
                "@type": "Organization", "@id": PUBLISHER_ID,
                "name": "WorthTrail",
                "url": f"{SITE_ORIGIN}/",
                "logo": f"{SITE_ORIGIN}/assets/icon-192.png",
                "email": SUPPORT_EMAIL,
            },
        ],
    }

    trust_html = "\n          ".join(f"<span>{e(item)}</span>" for item in h["hero_trust"])
    kpi_html = "\n      ".join(
        f"""<div class="kpi-item">
        <div class="kpi-val{' nums' if k.get('nums') else ''}">{e(k['val'])}</div>
        <div class="kpi-lbl">{e(k['lbl'])}</div>
      </div>"""
        for k in h["kpis"]
    )
    screen_files = ["returns", "dividends", "composition", "ai"]
    screens_html = "\n          ".join(
        f"""<figure class="screen-card">
            <div class="screen-shot">
              <img src="/assets/screens/{sc}-{sf}.webp" alt="{e(item['alt'])}" width="900" height="1957" loading="lazy">
            </div>
            <figcaption>
              <strong>{e(item['title'])}</strong>
              <span>{e(item['desc'])}</span>
            </figcaption>
          </figure>"""
        for sf, item in zip(screen_files, h["screens"])
    )
    pillars_html = "\n          ".join(
        f"""<div class="pillar">
            <div class="pillar-num">{e(p['num'])}</div>
            <h3>{e(p['title'])}</h3>
            <p>{e(p['desc'])}</p>
          </div>"""
        for p in h["pillars"]
    )
    plans_html = "\n          ".join(
        f"""<div class="plan{' featured' if pl.get('featured') else ''}">
            <div class="plan-tag">{e(pl['tag'])}</div>
            <div class="plan-price nums">{e(pl['price'])}{' <span>' + e(pl['unit']) + '</span>' if pl.get('unit') else ''}</div>
            <p>{e(pl['desc'])}</p>
          </div>"""
        for pl in h["plans"]
    )
    explore_html = "\n          ".join(
        f'<li><a href="{page_path(lang_cfg, item["page"]) if item.get("page") else item["href"]}">{e(item["title"])}</a> — {e(item["desc"])}</li>'
        for item in h["explore_items"]
    )

    head = render_head(
        lang_cfg,
        "home",
        h["title"],
        h["meta_description"],
        og_title=h["og_title"],
        og_description=h["og_description"],
        og_image=overview_img,
        json_ld=json_ld,
    )
    return f"""{head}
<body>
{render_header(lang_cfg, data, 'home')}

  <main>
  <header class="hero">
    <div class="hero-grid">
      <div>
        <p class="eyebrow">{e(h['hero_eyebrow'])}</p>
        <h1>{e(h['hero_h1'])}</h1>
        <p class="lead">{h['hero_lead_html']}</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{store_url(lang_cfg)}" rel="noopener">{e(h['cta_primary'])}</a>
          <a class="btn btn-secondary" href="{page_path(lang_cfg, 'vs')}">{e(h['cta_secondary'])}</a>
        </div>
        <div class="hero-trust">
          {trust_html}
          <span>WorthTrail {RELEASE['ios_version']} (iOS)</span>
        </div>
      </div>
      <div class="hero-visual">
        <div class="device-frame">
          <img src="/assets/screens/{sc}-overview.webp" alt="{e(h['hero_img_alt'])}" width="900" height="1957" loading="eager">
        </div>
      </div>
    </div>
  </header>

  <div class="kpi-strip">
    <div class="kpi-inner">
      {kpi_html}
    </div>
  </div>

  <div class="page-sections">
    <section class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">{e(h['screens_eyebrow'])}</p>
          <h2>{e(h['screens_h2'])}</h2>
          <p>{e(h['screens_lead'])}</p>
        </div>
        <div class="screen-gallery">
          {screens_html}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">{e(h['pillars_eyebrow'])}</p>
          <h2>{e(h['pillars_h2'])}</h2>
          <p>{e(h['pillars_lead'])}</p>
        </div>
        <div class="pillars">
          {pillars_html}
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="split-feature">
          <div>
            <p class="eyebrow">{e(h['mcp_eyebrow'])}</p>
            <h2>{e(h['mcp_h2'])}</h2>
            <p>{h['mcp_lead_html']}</p>
            <div class="callout">
              <p>{h['mcp_callout_html']}</p>
            </div>
            <p><a href="{page_path(lang_cfg, 'mcp')}">{e(h['mcp_link'])} &rarr;</a></p>
          </div>
          <div class="hero-visual">
            <div class="device-frame" style="max-width: 260px;">
              <img src="/assets/screens/{sc}-ai.webp" alt="{e(h['mcp_img_alt'])}" width="900" height="1957" loading="lazy">
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">{e(h['pricing_eyebrow'])}</p>
          <h2>{e(h['pricing_h2'])}</h2>
          <p>{e(h['pricing_lead'])}</p>
        </div>
        <div class="pricing-grid">
          {plans_html}
        </div>
      </div>
    </section>

    <section class="section-compact">
      <div class="container">
        <h2>{e(h['explore_h2'])}</h2>
        <ul>
          {explore_html}
        </ul>
      </div>
    </section>
  </div>
  </main>

{render_footer(lang_cfg, data, 'home')}
</body>
</html>
"""


def render_faq(lang_cfg: dict, data: dict) -> str:
    f = data["faq"]
    json_ld = {
        "@context": "https://schema.org",
        "@type": "FAQPage",
        "inLanguage": lang_cfg["html_lang"],
        "mainEntity": [
            {
                "@type": "Question",
                "name": item["q"],
                "acceptedAnswer": {"@type": "Answer", "text": plain_text(item["a_html"])},
            }
            for item in f["items"]
        ],
    }
    items_html = "\n\n      ".join(
        f"""<div class="faq-item">
        <h2>{e(item['q'])}</h2>
        <p>{item['a_html'].replace('__MCP_URL__', page_path(lang_cfg, 'mcp')).replace('__APP_STORE_URL__', store_url(lang_cfg))}</p>
      </div>"""
        for item in f["items"]
    )
    head = render_head(lang_cfg, "faq", f["title"], f["meta_description"], json_ld=json_ld)
    return f"""{head}
<body>
{render_header(lang_cfg, data, 'faq')}

  <main>
  <div class="hero">
    <div class="hero-compact">
      <p class="eyebrow">{e(f['eyebrow'])}</p>
      <h1>{e(f['h1'])}</h1>
      <p class="lead">{e(f['lead'])}</p>
    </div>
  </div>

  <div class="page-sections container-narrow">
    <section class="section-compact">
      {items_html}
    </section>
  </div>
  </main>

{render_footer(lang_cfg, data, 'faq')}
</body>
</html>
"""


def render_vs(lang_cfg: dict, data: dict) -> str:
    v = data["vs"]

    def render_table(headers_list: list[str], rows_list: list[list[str]]) -> str:
        headers = "".join(f"<th>{e(col)}</th>" for col in headers_list)
        rows_html = []
        for row in rows_list:
            cells = [f"<td><strong>{e(row[0])}</strong></td>"]
            for cell in row[1:]:
                cells.append(f"<td>{cell}</td>")
            rows_html.append(f"            <tr>\n              {''.join(cells)}\n            </tr>")
        return f"""      <div class="table-wrap">
        <table>
          <thead>
            <tr>{headers}</tr>
          </thead>
          <tbody>
{chr(10).join(rows_html)}
          </tbody>
        </table>
      </div>"""

    eu_section_html = ""
    if v.get("eu_table_rows"):
        eu_section_html = f"""
    <section class="section-compact" id="european-trackers">
      <h2>{e(v['eu_table_h2'])}</h2>
      <p>{e(v['eu_table_lead'])}</p>
{render_table(v['eu_table_headers'], v['eu_table_rows'])}
    </section>"""

    vs_deep_links = {
        "kubera": ("/vs/kubera/", "Read full WorthTrail vs Kubera comparison &rarr;"),
        "monarch": ("/vs/monarch-money/", "Read full WorthTrail vs Monarch Money comparison &rarr;"),
        "parqet-getquin": ("/vs/parqet/", "Read full WorthTrail vs Parqet &amp; getquin comparison &rarr;"),
        "portfolio-performance": ("/vs/portfolio-performance/", "Read full WorthTrail vs Portfolio Performance comparison &rarr;"),
    }

    sections_html = []
    for sec in v["sections"]:
        bullets = "\n        ".join(f"<li>{b}</li>" for b in sec["bullets_html"])
        deep_link_html = ""
        if lang_cfg["id"] == "en" and sec["id"] in vs_deep_links:
            href, label = vs_deep_links[sec["id"]]
            deep_link_html = f'\n      <p><a href="{href}">{label}</a></p>'
        sections_html.append(
            f"""    <section id="{e(sec['id'])}">
      <h2>{e(sec['h2'])}</h2>
      <ul>
        {bullets}
      </ul>{deep_link_html}
    </section>"""
        )

    head = render_head(lang_cfg, "vs", v["title"], v["meta_description"])
    return f"""{head}
<body>
{render_header(lang_cfg, data, 'vs')}

  <main>
  <div class="hero">
    <div class="hero-compact" style="max-width: var(--max);">
      <p class="eyebrow">{e(v['eyebrow'])}</p>
      <h1>{e(v['h1'])}</h1>
      <p class="lead">{v['lead_html']}</p>
    </div>
  </div>

  <div class="page-sections container">
    <section class="section-compact">
      <h2>{e(v['table_h2'])}</h2>
{render_table(v['table_headers'], v['table_rows'])}
      <p><em>{e(v['table_note'])}</em></p>
    </section>
{eu_section_html}

{chr(10).join(sections_html)}

    <section>
      <h2>{e(v['cta_h2'])}</h2>
      <p>{e(v['cta_lead'])}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="{store_url(lang_cfg)}" rel="noopener">{e(v['cta_primary'])}</a>
        <a class="btn btn-secondary" href="{page_path(lang_cfg, 'faq')}">{e(v['cta_secondary'])}</a>
      </div>
    </section>
  </div>
  </main>

{render_footer(lang_cfg, data, 'vs')}
</body>
</html>
"""


def render_mcp(lang_cfg: dict, data: dict) -> str:
    m = data["mcp"]
    sc = lang_cfg["screen"]
    json_ld = {
        "@context": "https://schema.org",
        "@type": "TechArticle",
        "inLanguage": lang_cfg["html_lang"],
        "headline": m["ld_headline"],
        "description": m["meta_description"],
        "url": page_url(lang_cfg, "mcp"),
    }
    spec_rows = "\n".join(
        f"""            <tr>
              <td><strong>{e(r[0])}</strong></td>
              <td>{r[1]}</td>
            </tr>"""
        for r in m["spec_rows"]
    )
    read_items = "\n            ".join(f"<li>{item}</li>" for item in m["read_items_html"])
    write_items = "\n            ".join(f"<li>{item}</li>" for item in m["write_items_html"])
    examples = "\n        ".join(f"<li><em>{e(q)}</em></li>" for q in m["example_questions"])
    security = "\n        ".join(f"<li>{item}</li>" for item in m["security_items_html"])

    guide_callout = related_section(m["related"], data["reference"]["labels"]["related"])
    workflows = sections_html(m.get("workflows", []))
    head = render_head(lang_cfg, "mcp", m["title"], m["meta_description"], json_ld=json_ld)
    return f"""{head}
<body>
{render_header(lang_cfg, data, 'mcp')}

  <main>
  <header class="hero">
    <div class="hero-grid">
      <div>
        <p class="eyebrow">{e(m['eyebrow'])}</p>
        <h1>{e(m['h1'])}</h1>
        <p class="lead">{m['lead_html']}</p>
        <div class="cta-row">
          <a class="btn btn-primary" href="{store_url(lang_cfg)}" rel="noopener">{e(m['cta_primary'])}</a>
          <a class="btn btn-secondary" href="{page_path(lang_cfg, 'faq')}">{e(m['cta_secondary'])}</a>
        </div>
      </div>
      <div class="hero-visual">
        <div class="device-frame" style="max-width: 268px;">
          <img src="/assets/screens/{sc}-ai.webp" alt="{e(m['img_alt'])}" width="900" height="1957" loading="eager">
        </div>
      </div>
    </div>
  </header>

  <div class="page-sections container-narrow">
{workflows}
    <section class="section-compact">
      <h2>{e(m['specs_h2'])}</h2>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>
              <th>{e(m['specs_col_prop'])}</th>
              <th>{e(m['specs_col_val'])}</th>
            </tr>
          </thead>
          <tbody>
{spec_rows}
          </tbody>
        </table>
      </div>
    </section>

    <section>
      <h2>{e(m['connect_h2'])}</h2>
      <p>{m['connect_intro_html']}</p>

      <h3>Claude Code</h3>
      <pre><code>claude mcp add --transport http --scope user worthtrail http://127.0.0.1:47821/mcp \\
  --header "Authorization: Bearer YOUR_TOKEN"</code></pre>

      <h3>Codex (<code>~/.codex/config.toml</code>)</h3>
      <pre><code>[mcp_servers.worthtrail]
url = "http://127.0.0.1:47821/mcp"
bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"</code></pre>
    </section>

    <section>
      <h2>{e(m['tools_h2'])}</h2>
      <div class="grid-2">
        <div class="fact-block">
          <h3>{e(m['read_h3'])}</h3>
          <ul>
            {read_items}
          </ul>
        </div>
        <div class="fact-block">
          <h3>{e(m['write_h3'])}</h3>
          <ul>
            {write_items}
          </ul>
        </div>
      </div>
    </section>

    <section>
      <h2>{e(m['examples_h2'])}</h2>
      <ul>
        {examples}
      </ul>
    </section>

    <section>
      <h2 id="security">{e(m['security_h2'])}</h2>
      <ul>
        {security}
      </ul>
    </section>{guide_callout}
  </div>
  </main>

{render_footer(lang_cfg, data, 'mcp')}
</body>
</html>
"""


def render_support(lang_cfg: dict, data: dict) -> str:
    s = data["support"]
    topic_cards = []
    for t in s["topics"]:
        subj = urllib.parse.quote(t["subject"])
        topic_cards.append(
            f"""        <a class="topic-card" href="mailto:{SUPPORT_EMAIL}?subject={subj}">
          <div>
            <div class="topic-tag">{e(t['tag'])}</div>
            <h3>{e(t['title'])}</h3>
            <p>{e(t['desc'])}</p>
          </div>
          <span class="topic-action">{e(t['action'])} &rarr;</span>
        </a>"""
        )

    accordions = []
    for idx, g in enumerate(s["help_groups"]):
        open_attr = " open" if idx == 0 else ""
        bullets = "\n            ".join(f"<li>{item}</li>" for item in g["items_html"])
        accordions.append(
            f"""        <details{open_attr}>
          <summary>{e(g['title'])}</summary>
          <div class="help-body">
            <ul>
              {bullets}
            </ul>
          </div>
        </details>"""
        )

    head = render_head(lang_cfg, "support", s["title"], s["meta_description"])
    return f"""{head}
<body>
{render_header(lang_cfg, data, 'support')}

  <main>
  <div class="hero">
    <div class="hero-compact">
      <p class="eyebrow">{e(s['eyebrow'])}</p>
      <h1>{e(s['h1'])}</h1>
      <p class="lead">{s['lead_html']}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="mailto:{SUPPORT_EMAIL}?subject={urllib.parse.quote(s['default_subject'])}">{e(s['cta_email'])}</a>
        <a class="btn btn-secondary" href="{page_path(lang_cfg, 'faq')}">{e(s['cta_faq'])}</a>
      </div>
    </div>
  </div>

  <div class="page-sections container-narrow">
    <section class="section-compact">
      <h2>{e(s['contact_h2'])}</h2>
      <p>{e(s['contact_lead'])}</p>
      <div class="topic-grid">
{chr(10).join(topic_cards)}
      </div>
    </section>

    <section>
      <h2>{e(s['diagnostics_h2'])}</h2>
      <p>{s['diagnostics_p1_html']}</p>
      <div class="callout">
        <p>{s['privacy_callout_html']}</p>
      </div>
    </section>

    <section>
      <h2>{e(s['help_h2'])}</h2>
      <p>{e(s['help_lead'])}</p>
      <div class="help-accordion">
{chr(10).join(accordions)}
      </div>
    </section>

    <section>
      <h2>{e(s['more_h2'])}</h2>
      <ul>
        <li><a href="{page_path(lang_cfg, 'faq')}">{e(s['more_faq'])}</a></li>
        <li><a href="{page_path(lang_cfg, 'mcp')}">{e(s['more_mcp'])}</a></li>
        <li><a href="{page_path(lang_cfg, 'privacy')}">{e(s['more_privacy'])}</a></li>
      </ul>
    </section>
  </div>
  </main>

{render_footer(lang_cfg, data, 'support')}
</body>
</html>
"""


def render_privacy(lang_cfg: dict, data: dict) -> str:
    p = data["privacy"]
    lang_pills = []
    for cfg in LANGUAGES:
        is_cur = ' aria-current="true"' if cfg["id"] == lang_cfg["id"] else ""
        lang_pills.append(
            f'        <a href="{page_path(cfg, "privacy")}"{is_cur}>{e(cfg["name"])}</a>'
        )

    glance_html = "\n      ".join(
        f"""<div class="kpi-item">
        <div class="kpi-val">{e(item['val'])}</div>
        <div class="kpi-lbl">{e(item['lbl'])}</div>
      </div>"""
        for item in p["glance"]
    )

    flow_headers = "".join(f"<th>{e(c)}</th>" for c in p["flow_headers"])
    flow_rows = "\n".join(
        "            <tr>" + "".join(f"<td>{c}</td>" for c in row) + "</tr>"
        for row in p["flow_rows"]
    )

    sections_html = []
    for idx, sec in enumerate(p["sections"], start=1):
        paras = "\n      ".join(
            f"<p>{para.replace('__SUPPORT_URL__', page_path(lang_cfg, 'support'))}</p>"
            for para in sec["paragraphs_html"]
        )
        sections_html.append(
            f"""    <section class="policy-section">
      <div class="policy-num">{idx:02d}</div>
      <h2>{e(sec['title'])}</h2>
      {paras}
    </section>"""
        )

    head = render_head(lang_cfg, "privacy", p["title"], p["meta_description"])
    return f"""{head}
<body>
{render_header(lang_cfg, data, 'privacy')}

  <main>
  <div class="hero">
    <div class="hero-compact">
      <p class="eyebrow">{e(p['eyebrow'])}</p>
      <h1>{e(p['h1'])}</h1>
      <p class="lead">{e(p['lead'])}</p>
      <div class="policy-meta">
        <span>{e(p['effective_date'])}</span>
        <span>{e(p['applies_to'])}</span>
      </div>
      <div class="lang-pills" aria-label="{e(data['nav']['language_label'])}">
{chr(10).join(lang_pills)}
      </div>
    </div>
  </div>

  <div class="kpi-strip">
    <div class="kpi-inner">
      {glance_html}
    </div>
  </div>

  <div class="page-sections container-narrow">
    <section class="section-compact">
      <h2>{e(p['flow_h2'])}</h2>
      <p>{e(p['flow_lead'])}</p>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>{flow_headers}</tr>
          </thead>
          <tbody>
{flow_rows}
          </tbody>
        </table>
      </div>
    </section>

{chr(10).join(sections_html)}
  </div>
  </main>

{render_footer(lang_cfg, data, 'privacy')}
</body>
</html>
"""


def render_longtail(
    item: dict,
    lang_cfg: dict,
    data: dict,
) -> str:
    page = item["slug"]
    canonical = page_url(lang_cfg, page)
    is_zh = lang_cfg["id"] == "zh-Hans"
    faq_heading = "常见问题" if is_zh else "Frequently Asked Questions"
    related_heading = "延伸阅读" if is_zh else "Explore Related Pages"
    cta_primary = data["nav"]["download_cta"]
    cta_secondary = data["nav"]["compare"] if item["nav_active"] != "vs" else data["nav"]["faq"]
    cta_secondary_href = page_path(lang_cfg, "vs" if item["nav_active"] != "vs" else "faq")

    # Structured data: BreadcrumbList + WebPage/TechArticle + FAQPage
    breadcrumb_ld = {
        "@type": "BreadcrumbList",
        "itemListElement": [
            {
                "@type": "ListItem",
                "position": idx,
                "name": crumb["name"],
                "item": f"{SITE_ORIGIN}{crumb['path']}",
            }
            for idx, crumb in enumerate(item["breadcrumb"], start=1)
        ],
    }
    article_ld = {
        "@type": item.get("schema_type", "WebPage"),
        "inLanguage": lang_cfg["html_lang"],
        "url": canonical,
        "name": item["title"],
        "headline": item["title"],
        "description": item["meta_description"],
        "author": {"@id": PUBLISHER_ID},
    }
    faq_ld = {
        "@type": "FAQPage",
        "inLanguage": lang_cfg["html_lang"],
        "mainEntity": [
            {
                "@type": "Question",
                "name": f["q"],
                "acceptedAnswer": {"@type": "Answer", "text": f["a_plain"]},
            }
            for f in item["faq"]
        ],
    }
    head = render_head(lang_cfg, page, item["title"], item["meta_description"],
                       json_ld={"@graph": [breadcrumb_ld, article_ld, faq_ld]})

    wt_items = "\n            ".join(f"<li>{li}</li>" for li in item["choose_wt_items"])
    other_items = "\n            ".join(f"<li>{li}</li>" for li in item["choose_other_items"])

    headers = "".join(f"<th>{e(col)}</th>" for col in item["table_headers"])
    rows_html = []
    for row in item["table_rows"]:
        cells = [f"<td><strong>{row[0]}</strong></td>"] + [f"<td>{c}</td>" for c in row[1:]]
        rows_html.append(f"            <tr>\n              {''.join(cells)}\n            </tr>")

    extra_sections = []
    for sec in item.get("sections", []):
        paras = "\n      ".join(
            p if p.lstrip().startswith("<ul") else f"<p>{p}</p>"
            for p in sec["paragraphs_html"]
        )
        extra_sections.append(
            f"""    <section>
      <h2>{e(sec['h2'])}</h2>
      {paras}
    </section>"""
        )

    faq_html = "\n\n      ".join(
        f"""<div class="faq-item">
        <h3>{e(f['q'])}</h3>
        <p>{e(f['a_plain'])}</p>
      </div>"""
        for f in item["faq"]
    )
    related_html = "\n        ".join(
        f'<li><a href="{e(r["path"])}">{e(r["title"])}</a></li>' for r in item["related"]
    )
    return f"""{head}
<body>
{render_header(lang_cfg, data, page)}
{breadcrumb_html(item["breadcrumb"])}

  <main>
  <div class="hero">
    <div class="hero-compact">
      <p class="eyebrow">{e(item['eyebrow'])}</p>
      <h1>{item['h1']}</h1>
      <p class="lead">{item['lead_html']}</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="{store_url(lang_cfg)}" rel="noopener">{e(cta_primary)}</a>
        <a class="btn btn-secondary" href="{cta_secondary_href}">{e(cta_secondary)}</a>
      </div>
    </div>
  </div>

  <div class="page-sections container-narrow">
    <section class="section-compact">
      <h2>{e(item['verdict_h2'])}</h2>
      <div class="grid-2">
        <div class="fact-block">
          <h3>{e(item['choose_wt_title'])}</h3>
          <ul>
            {wt_items}
          </ul>
        </div>
        <div class="fact-block">
          <h3>{e(item['choose_other_title'])}</h3>
          <ul>
            {other_items}
          </ul>
        </div>
      </div>
    </section>

    <section>
      <h2>{e(item['table_h2'])}</h2>
      <div class="table-wrap">
        <table>
          <thead>
            <tr>{headers}</tr>
          </thead>
          <tbody>
{chr(10).join(rows_html)}
          </tbody>
        </table>
      </div>
      <p><em>{e(item['table_note'])}</em></p>
    </section>

{chr(10).join(extra_sections)}

    <section>
      <h2>{e(faq_heading)}</h2>
      {faq_html}
    </section>

    <section>
      <h2>{e(related_heading)}</h2>
      <ul>
        {related_html}
      </ul>
    </section>
  </div>
  </main>

{render_footer(lang_cfg, data, item['nav_active'])}
</body>
</html>
"""


def render_robots() -> str:
    bots = [
        "*",
        "GPTBot",
        "OAI-SearchBot",
        "ChatGPT-User",
        "ClaudeBot",
        "Claude-SearchBot",
        "PerplexityBot",
        "Google-Extended",
        "Applebot-Extended",
        "Bingbot",
    ]
    blocks = [f"User-agent: {bot}\nAllow: /" for bot in bots]
    return "\n\n".join(blocks) + f"\n\nSitemap: {SITE_ORIGIN}/sitemap.xml\n"


def render_sitemap(routes: list[tuple[dict, str]]) -> str:
    rows = []
    for cfg, page in routes:
        links = [f'    <xhtml:link rel="alternate" hreflang="{lang}" href="{url}"/>'
                 for lang, url in alternates(page).items()]
        rows.extend(["  <url>", f"    <loc>{page_url(cfg, page)}</loc>", *links, "  </url>"])
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(rows) + "\n</urlset>\n")


def render_article(cfg: dict, data: dict, page: str, article: dict) -> str:
    labels = data["reference"]["labels"]
    crumbs = [{"name": data["nav"]["overview"], "path": page_path(cfg, "home")}]
    if page.startswith("mcp/"):
        crumbs.append({"name": data["nav"]["mcp"], "path": page_path(cfg, "mcp")})
        if page.startswith("mcp/tools/"):
            crumbs.append({"name": labels["directory"], "path": page_path(cfg, "mcp/tools")})
    crumbs.append({"name": article["h1"], "path": page_path(cfg, page)})
    graph = [{"@type": article.get("type", "TechArticle"), "headline": article["h1"],
              "description": article["description"], "inLanguage": cfg["html_lang"]},
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": i, "name": c["name"], "item": SITE_ORIGIN + c["path"]}
                 for i, c in enumerate(crumbs, 1)]}]
    head = render_head(cfg, page, article["title"], article["description"], json_ld={"@graph": graph})
    body = render_body(article, labels["faq"])
    related = related_section(article.get("related", []), labels["related"])
    return f"""{head}
<body>
{render_header(cfg, data, page)}
{breadcrumb_html(crumbs)}
<main>
  <header class="hero"><div class="hero-compact">
    <h1>{e(article["h1"])}</h1>
    <p class="lead">{article["lead"]}</p>
  </div></header>
  <div class="page-sections container-narrow">{body}{related}
    <p class="cta-row"><a class="btn btn-primary" href="{store_url(cfg)}">{e(data["nav"]["download_cta"])}</a></p>
  </div>
</main>
{render_footer(cfg, data, page)}
</body></html>
"""


RENDERERS = {
    "home": render_home,
    "faq": render_faq,
    "vs": render_vs,
    "mcp": render_mcp,
    "support": render_support,
    "privacy": render_privacy,
}


def build() -> int:
    loaded = {}
    lang_map = {cfg["id"]: cfg for cfg in LANGUAGES}
    for cfg in LANGUAGES:
        path = CONTENT_DIR / f"{cfg['id']}.json"
        if not path.exists():
            print(f"ERROR: missing content file {path}", file=sys.stderr)
            return 1
        data = json.loads(path.read_text(encoding="utf-8"))
        data["reference"] = json.loads((CONTENT_DIR / "reference" / path.name).read_text(encoding="utf-8"))
        loaded[cfg["id"]] = data

    catalog = json.loads((CONTENT_DIR / "mcp-tools.json").read_text())
    articles = load_articles(CONTENT_DIR, catalog, RELEASE, LANGUAGES, loaded)
    routes = []
    for cfg in LANGUAGES:
        data = loaded[cfg["id"]]
        for page in PAGES:
            out = output_file(cfg, page)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(RENDERERS[page](cfg, data), encoding="utf-8")
            routes.append((cfg, page))
    for item in json.loads(LONGTAIL_FILE.read_text()):
        cfg = lang_map[item["lang"]]
        page = item["slug"]
        out = output_file(cfg, page)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(render_longtail(item, cfg, loaded[cfg["id"]]), encoding="utf-8")
        routes.append((cfg, page))
    for lang, pages in articles.items():
        cfg = lang_map[lang]
        for page, article in pages.items():
            out = output_file(cfg, page)
            out.parent.mkdir(parents=True, exist_ok=True)
            out.write_text(render_article(cfg, loaded[lang], page, article), encoding="utf-8")
            routes.append((cfg, page))
    (DOCS_DIR / "robots.txt").write_text(render_robots(), encoding="utf-8")
    (DOCS_DIR / "sitemap.xml").write_text(render_sitemap(routes), encoding="utf-8")
    render_llms(DOCS_DIR, SITE_ORIGIN, APP_STORE_URL, loaded, articles, catalog, LANGUAGES)
    print(f"Generated {len(routes)} static pages, sitemap, robots and both Markdown indexes.")
    return 0


if __name__ == "__main__":
    raise SystemExit(build())
