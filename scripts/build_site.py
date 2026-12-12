"""Static site generator for worthtrail.app.

Zero external dependencies. Reads content/<lang>.json and writes static HTML
pages, robots.txt, and sitemaps into docs/.
"""

from __future__ import annotations

import argparse
import html
import json
import pathlib
import sys
import urllib.parse

from editions import PageEditions, add_dates
from public_docs import (
    breadcrumb_html,
    comparison_rows,
    load_articles,
    plain_text,
    related_section,
    render_body,
    render_llms,
    render_markdown,
    sections_html,
)
from site_facts import (
    APP_STORE_URL, FACTS, MAC_ENDPOINT, MCP, SAME_AS_URLS, SITE_ORIGIN,
    offer_region, price, resolve_facts, software_offers,
)

ROOT = pathlib.Path(__file__).resolve().parent.parent
CONTENT_DIR = ROOT / "content"
LONGTAIL_FILE = CONTENT_DIR / "longtail.json"
RELEASE_FILE = CONTENT_DIR / "release.json"
FACTS_FILE = CONTENT_DIR / "site-facts.json"
CATALOG_FILE = CONTENT_DIR / "mcp-tools.json"
TOOL_NOTES_FILE = CONTENT_DIR / "tool-notes.json"
DOCS_DIR = ROOT / "docs"
SITEMAP_NS = "http://www.sitemaps.org/schemas/sitemap/0.9"
XHTML_NS = "http://www.w3.org/1999/xhtml"
SITEMAP_FILES = {"en": "sitemap-en.xml", "zh-Hans": "sitemap-zh.xml", None: "sitemap-i18n.xml"}
SUPPORT_EMAIL = "support@worthtrail.app"
SUPPORT_URL = SITE_ORIGIN + "/support/"
RELEASE = json.loads(RELEASE_FILE.read_text())
PRODUCT_ID = SITE_ORIGIN + "/#application"
PUBLISHER_ID = SITE_ORIGIN + "/#publisher"
SHARE_IMAGE = SITE_ORIGIN + "/assets/share.png"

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
    {"id": "ja", "prefix": "/ja", "hreflang": "ja", "html_lang": "ja", "name": "日本語", "short": "JA", "screen": "ja", "store": "jp"},
    {"id": "ko", "prefix": "/ko", "hreflang": "ko", "html_lang": "ko", "name": "한국어", "short": "KO", "screen": "ko", "store": "kr"},
    {"id": "ar", "prefix": "/ar", "hreflang": "ar", "html_lang": "ar", "name": "العربية", "short": "AR", "screen": "ar", "dir": "rtl"},
]

PAGES = ["home", "faq", "vs", "mcp", "support", "privacy"]
UPDATED_LABELS = {
    "en": "Updated", "zh-Hans": "最后更新", "zh-Hant": "最後更新",
    "de": "Aktualisiert am", "fr": "Mis à jour le", "es": "Actualizado el",
    "it": "Aggiornato il", "pt-PT": "Atualizado em", "nl": "Bijgewerkt op",
    "sv": "Uppdaterad", "da": "Opdateret", "no": "Oppdatert", "fi": "Päivitetty",
    "ru": "Обновлено", "ja": "更新日", "ko": "업데이트", "ar": "آخر تحديث",
}
OG_LOCALES = dict(zip(
    (cfg["id"] for cfg in LANGUAGES),
    ("en_US", "zh_CN", "zh_TW", "de_DE", "fr_FR", "es_ES", "it_IT", "pt_PT",
     "nl_NL", "sv_SE", "da_DK", "nb_NO", "fi_FI", "ru_RU", "ja_JP", "ko_KR", "ar_SA"),
    strict=True,
))


def e(text: str) -> str:
    return html.escape(str(text), quote=True)


def page_path(lang_cfg: dict, page: str) -> str:
    prefix = lang_cfg["prefix"]
    if page == "home":
        return f"{prefix}/" if prefix else "/"
    return f"{prefix}/{page}/"


def store_url(cfg: dict) -> str:
    storefront = cfg.get("store", "cn" if cfg["id"] == "zh-Hans" else "")
    return APP_STORE_URL.replace(".com/", f".com/{storefront}/") if storefront else APP_STORE_URL


def page_url(lang_cfg: dict, page: str) -> str:
    return f"{SITE_ORIGIN}{page_path(lang_cfg, page)}"


def output_file(lang_cfg: dict, page: str) -> pathlib.Path:
    rel = page_path(lang_cfg, page).lstrip("/")
    return DOCS_DIR / rel / "index.html" if rel else DOCS_DIR / "index.html"


def translations(page: str) -> list[dict]:
    return [cfg for cfg in LANGUAGES if page in cfg["pages"]]


def alternates(page: str) -> dict[str, str]:
    result = {c["hreflang"]: page_url(c, page) for c in translations(page)}
    if "en" in result:
        result["x-default"] = result["en"]
    return result


def render_hreflangs(page: str) -> str:
    return "\n".join(f'  <link rel="alternate" hreflang="{lang}" href="{url}">'
                     for lang, url in alternates(page).items())


def render_header(lang_cfg: dict, data: dict, current_page: str) -> str:
    nav = data["nav"]

    def nav_link(page: str, label: str) -> str:
        cur = ' aria-current="page"' if current_page == page else ""
        return f'<a href="{page_path(lang_cfg, page)}"{cur}>{e(label)}</a>'

    nav_items = [
        ("home", "overview", "overview"), ("faq", "faq", "faq_long"),
        ("vs", "compare", "compare_long"), ("mcp", "mcp", "mcp_long"),
        ("support", "support", "support"), ("privacy", "privacy", "privacy_long"),
    ]
    available = [(page, short, long) for page, short, long in nav_items if page in lang_cfg["pages"]]
    links = [(page, nav[short], nav[long]) for page, short, long in available]
    if "changelog" in lang_cfg["pages"]:
        release_label = data["reference"]["labels"]["release"]
        links.append(("changelog", release_label, release_label))
    desktop_nav = "\n        ".join(nav_link(page, short) for page, short, _ in links)
    mobile_nav = "\n          ".join(nav_link(page, long) for page, _, long in links)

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
        {desktop_nav}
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
          {mobile_nav}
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
    for page, key in [
        ("home", "overview"),
        ("faq", "faq"),
        ("vs", "compare"),
        ("mcp", "mcp"),
        ("privacy", "privacy_long"),
        ("support", "support"),
    ]:
        if page in lang_cfg["pages"] and page != current_page:
            links.append(f'<a href="{page_path(lang_cfg, page)}">{e(nav[key])}</a>')
    labels = data.get("reference", {}).get("labels", {})
    if "guides" in lang_cfg["pages"] and current_page != "guides":
        links.append(f'<a href="{page_path(lang_cfg, "guides")}">{e(data["site"]["guide_label"])}</a>')
    for route, key in (("mcp/tools", "directory"), ("changelog", "release")):
        if route in lang_cfg["pages"] and route != current_page:
            links.append(f'<a href="{page_path(lang_cfg, route)}">{e(labels[key])}</a>')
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
    json_ld: dict | None = None,
    crumbs: list[dict] | None = None,
) -> str:
    canonical = page_url(lang_cfg, page)
    image = SHARE_IMAGE
    og_block = f"""
  <meta property="og:type" content="{'article' if page == 'mcp' or '/' in page or page == 'changelog' else 'website'}">
  <meta property="og:site_name" content="WorthTrail">
  <meta property="og:locale" content="{OG_LOCALES[lang_cfg['id']]}">
  <meta property="og:title" content="{e(og_title or title)}">
  <meta property="og:description" content="{e(og_description or description)}">
  <meta property="og:url" content="{canonical}">
  <meta property="og:image" content="{e(image)}">
  <meta property="og:image:type" content="image/png">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="WorthTrail">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(og_title or title)}">
  <meta name="twitter:description" content="{e(og_description or description)}">
  <meta name="twitter:image" content="{e(image)}">
  <meta name="twitter:image:alt" content="WorthTrail">"""
    graph = json_ld.get("@graph", [json_ld]) if json_ld else []
    if crumbs:
        graph.append({"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": index, "name": crumb["name"],
             "item": SITE_ORIGIN + crumb["path"]} for index, crumb in enumerate(crumbs, 1)
        ]})
    for entity in graph:
        entity.pop("@context", None)
    web = next((node for node in graph if node["@type"] in ("WebPage", "FAQPage")), None)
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

    direction = f' dir="{lang_cfg["dir"]}"' if "dir" in lang_cfg else ""
    return f"""<!DOCTYPE html>
<html lang="{lang_cfg['html_lang']}"{direction}>
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(description)}">
  <link rel="canonical" href="{canonical}">
{render_hreflangs(page)}
  <link rel="alternate" type="text/markdown" href="{canonical}index.md">
  <link rel="describedby" href="{lang_cfg['prefix']}/llms.txt">
  <script src="/assets/site-language.js"{language_script_attrs}></script>
  <link rel="icon" type="image/png" href="/assets/icon-192.png">
  <link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">{og_block}
  <link rel="stylesheet" href="/assets/style.css">{ld_block}
</head>"""


def breadcrumbs(cfg, data, page, label):
    parents = [("home", data["nav"]["overview"])]
    for prefix, name in (
        ("vs", data["nav"]["compare"]), ("guides", data["site"]["guide_label"]),
        ("mcp", data["nav"]["mcp"]), ("mcp/tools", data["reference"]["labels"]["directory"]),
    ):
        if page.startswith(prefix + "/"):
            parents.append((prefix, name))
    return [{"name": name, "path": page_path(cfg, route)} for route, name in [*parents, (page, label)]]


def faq_entity(items):
    return {"@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": question,
         "acceptedAnswer": {"@type": "Answer", "text": plain_text(answer)}}
        for question, answer in items
    ]}


def pricing_note(data):
    return f'<p class="pricing-note">{e(data["site"]["pricing_note"])}</p>'


def comparison_notes(note, data):
    label = e(data["site"]["comparison_updated"])
    return f'<p class="comparison-updated">{label}: <time datetime="__EDITION_MONTH__">__EDITION_MONTH__</time></p>\n      <p><em>{e(note)}</em></p>\n      {pricing_note(data)}'


def home_entities(lang_cfg: dict, full_home: dict, description: str, local_home: dict | None = None) -> list[dict]:
    reference_cfg = LANGUAGES[0] if lang_cfg.get("landing") else lang_cfg
    sc = reference_cfg["screen"]
    region = offer_region(lang_cfg["id"])
    overview_img = f"{SITE_ORIGIN}/assets/screens/{sc}-overview.webp"
    feature_list = (local_home or {}).get("feature_list") or [
        f"{item['title']}: {item['desc']}" for item in (*full_home["pillars"], *full_home["screens"])
    ]
    offer_names = (local_home or {}).get("offers") or full_home["offers"]

    return [
        {
            "@type": "SoftwareApplication",
            "@id": PRODUCT_ID,
            "alternateName": RELEASE["names"].get(lang_cfg["id"], RELEASE["names"]["en"]),
            "releaseNotes": page_url(reference_cfg, "changelog"),
            "publisher": {"@id": PUBLISHER_ID},
            "name": "WorthTrail",
            "applicationCategory": "FinanceApplication",
            "operatingSystem": ", ".join(FACTS["platforms"]),
            "softwareVersion": RELEASE["ios_version"],
            "isAccessibleForFree": True,
            "url": SITE_ORIGIN + "/",
            "downloadUrl": APP_STORE_URL,
            "installUrl": store_url(lang_cfg),
            "softwareHelp": {
                "@type": "CreativeWork",
                "url": page_url(reference_cfg, "support"),
            },
            "sameAs": SAME_AS_URLS,
            "image": overview_img,
            "screenshot": [f"{SITE_ORIGIN}/assets/screens/{sc}-{name}.webp"
                           for name in ("overview", "returns", "dividends", "composition", "ai")],
            "description": description,
            "featureList": feature_list,
            "offers": software_offers(offer_names, region),
        },
        {"@type": "WebSite", "@id": SITE_ORIGIN + "/#website", "name": "WorthTrail",
         "url": SITE_ORIGIN + "/", "publisher": {"@id": PUBLISHER_ID}},
        {
            "@type": "Organization", "@id": PUBLISHER_ID,
            "name": "WorthTrail",
            "url": f"{SITE_ORIGIN}/",
            "logo": f"{SITE_ORIGIN}/assets/icon-192.png",
            "email": SUPPORT_EMAIL,
            "sameAs": SAME_AS_URLS,
            "contactPoint": {
                "@type": "ContactPoint",
                "contactType": "customer support",
                "email": SUPPORT_EMAIL,
                "url": SUPPORT_URL,
            },
        },
    ]


def render_home(lang_cfg: dict, data: dict) -> str:
    h = data["home"]
    sc = lang_cfg["screen"]
    region = offer_region(lang_cfg["id"])
    target_cfg = lambda page: lang_cfg if page in lang_cfg["pages"] else LANGUAGES[0]
    graph = home_entities(lang_cfg, h, h["meta_description"])
    faq_section_html = ""
    if h.get("faq"):
        faq_items = [(question, e(answer)) for question, answer in h["faq"]]
        graph.append(faq_entity(faq_items))
        faq_blocks = "\n          ".join(
            f'<div class="faq-item"><h3>{e(question)}</h3><p>{answer}</p></div>'
            for question, answer in faq_items
        )
        faq_label = data["reference"]["labels"]["faq"]
        faq_section_html = f"""
    <section class="section-compact">
      <div class="container">
        <h2>{e(faq_label)}</h2>
        {faq_blocks}
      </div>
    </section>"""
    json_ld = {"@graph": graph}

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
            <div class="plan-price nums">{e(pl.get('display') or price(plan, region))}{' <span>' + e(pl['unit']) + '</span>' if pl.get('unit') else ''}</div>
            <p>{e(pl['desc'])}</p>
          </div>"""
        for plan, pl in zip(("free", "yearly", "lifetime"), h["plans"], strict=True)
    )
    us_plan_link = data["site"].get("us_plan_link")
    local_prices = f'\n        <p><a href="/?lang=en#pricing">{e(us_plan_link)}</a></p>' if us_plan_link else ""
    explore_html = "\n          ".join(
        f'<li><a href="{page_path(target_cfg(item["page"]), item["page"]) if item.get("page") else item["href"]}">{e(item["title"])}</a> — {e(item["desc"])}</li>'
        for item in h["explore_items"]
    )

    head = render_head(
        lang_cfg,
        "home",
        h["title"],
        h["meta_description"],
        og_title=h["og_title"],
        og_description=h["og_description"],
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
          <a class="btn btn-secondary" href="{page_path(target_cfg('vs'), 'vs')}">{e(h['cta_secondary'])}</a>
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
            <p><a href="{page_path(target_cfg('mcp'), 'mcp')}">{e(h['mcp_link'])} &rarr;</a></p>
          </div>
          <div class="hero-visual">
            <div class="device-frame" style="max-width: 260px;">
              <img src="/assets/screens/{sc}-ai.webp" alt="{e(h['mcp_img_alt'])}" width="900" height="1957" loading="lazy">
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="section" id="pricing">
      <div class="container">
        <div class="section-head">
          <p class="eyebrow">{e(h['pricing_eyebrow'])}</p>
          <h2>{e(h['pricing_h2'])}</h2>
          <p>{e(h['pricing_lead'])}</p>
        </div>
        <div class="pricing-grid">
          {plans_html}
        </div>
        {pricing_note(data)}{local_prices}
      </div>
    </section>

    <section class="section-compact">
      <div class="container">
        <h2>{e(h['explore_h2'])}</h2>
        <p><a href="{page_path(target_cfg('guides'), 'guides')}">{e(data['site']['guide_title'])}</a></p>
        <ul>
          {explore_html}
        </ul>
      </div>
    </section>{faq_section_html}
  </div>
  </main>

{render_footer(lang_cfg, data, 'home')}
</body>
</html>
"""


def render_faq(lang_cfg: dict, data: dict) -> str:
    f = data["faq"]
    items = [
        (item["q"], item["a_html"].replace("__MCP_URL__", page_path(lang_cfg, "mcp"))
         .replace("__APP_STORE_URL__", store_url(lang_cfg)))
        for item in f["items"]
    ]
    items_html = "\n\n      ".join(
        f"""<div class="faq-item">
        <h2>{e(question)}</h2>
        <p>{answer}</p>
      </div>"""
        for question, answer in items
    )
    head = render_head(lang_cfg, "faq", f["title"], f["meta_description"],
                       json_ld=faq_entity(items), crumbs=breadcrumbs(lang_cfg, data, "faq", f["h1"]))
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
        headers = "".join(f'<th scope="col">{e(col)}</th>' for col in headers_list)
        rows_html = []
        for row in rows_list:
            cells = [f'<th scope="row">{e(row[0])}</th>']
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
        "en": {
            "kubera": ("/vs/kubera/", "Read the full WorthTrail vs. Kubera comparison"),
            "monarch": ("/vs/monarch-money/", "Read the full WorthTrail vs. Monarch Money comparison"),
            "parqet-getquin": ("/vs/parqet/", "Read the full WorthTrail vs. Parqet and getquin comparison"),
            "portfolio-performance": ("/vs/portfolio-performance/", "Read the full WorthTrail vs. Portfolio Performance comparison"),
        },
        "zh-Hans": {
            "youzhiyouxing": ("/zh/vs/youzhiyouxing/", "查看 WorthTrail 与有知有行记账完整对比"),
            "xueqiu": ("/zh/vs/xueqiu/", "查看 WorthTrail 与雪球组合完整对比"),
            "excel": ("/zh/vs/excel/", "查看 WorthTrail 与 Excel 手工表格完整对比"),
        },
    }

    sections_html = []
    for sec in v["sections"]:
        bullets = "\n        ".join(f"<li>{b}</li>" for b in sec["bullets_html"])
        deep_link_html = ""
        lang_links = vs_deep_links.get(lang_cfg["id"], {})
        if sec["id"] in lang_links:
            href, label = lang_links[sec["id"]]
            deep_link_html = f'\n      <p><a href="{href}">{e(label)} &rarr;</a></p>'
        sections_html.append(
            f"""    <section id="{e(sec['id'])}">
      <h2>{e(sec['h2'])}</h2>
      <ul>
        {bullets}
      </ul>{deep_link_html}
    </section>"""
        )

    head = render_head(lang_cfg, "vs", v["title"], v["meta_description"],
                       crumbs=breadcrumbs(lang_cfg, data, "vs", v["h1"]))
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
      {comparison_notes(v['table_note'], data)}
{render_table(v['table_headers'], comparison_rows(v, v.get('mcp_comparison')))}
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


def mcp_examples(copy):
    token = MCP["tokenPlaceholder"]
    claude_code = (f'claude mcp add --transport http --scope user worthtrail {MAC_ENDPOINT} \\'
                   f'\n  --header "Authorization: Bearer {token}"')
    codex = f'[mcp_servers.worthtrail]\nurl = "{MAC_ENDPOINT}"'
    codex_auth = f'http_headers = {{ Authorization = "Bearer {token}" }}'
    examples = []
    if copy:
        desktop = json.dumps({"mcpServers": {"worthtrail": {"command": "npx", "args": [
            "-y", "mcp-remote@0.18.1", MAC_ENDPOINT, "--transport", "http-only", "--allow-http",
            "--header", f"Authorization:Bearer {token}",
        ]}}}, indent=2)
        examples.append(("Claude Desktop", f'<p>{copy["desktop_intro"]}</p>', desktop))
    else:
        claude_code = claude_code.replace(token, "YOUR_TOKEN")
        codex_auth = 'bearer_token_env_var = "WORTHTRAIL_MCP_TOKEN"'
    examples.extend([("Claude Code", "", claude_code),
                     ("Codex", '<p><code>~/.codex/config.toml</code> · <code>%USERPROFILE%\\.codex\\config.toml</code></p>',
                      f"{codex}\n{codex_auth}")])
    attrs = ""
    if copy:
        attrs = (f' data-copy="{e(copy["copy"])}" data-copied="{e(copy["copied"])}"'
                 f' data-copy-failed="{e(copy["copy_failed"])}"')
    return "\n".join(f'<h3>{name}</h3>{intro}<pre{attrs}><code>{e(code)}</code></pre>'
                     for name, intro, code in examples)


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
    copy = m.get("setup")
    guardrails = ""
    if copy:
        rows = "".join(f'<tr><th scope="row">{e(label)}</th><td>{e(detail)}</td></tr>'
                       for label, detail in copy["guardrails"])
        guardrails = f'\n      <div class="table-wrap mcp-guardrails"><table><caption>{e(copy["guardrails_caption"])}</caption><tbody>{rows}</tbody></table></div>'
    head = render_head(lang_cfg, "mcp", m["title"], m["meta_description"], json_ld=json_ld,
                       crumbs=breadcrumbs(lang_cfg, data, "mcp", m["h1"]))
    script = '<script defer src="/assets/copy-code.js"></script>' if copy else ""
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
      {mcp_examples(copy)}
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
      <h2 id="security">{e(m['security_h2'])}</h2>{guardrails}
      <ul>
        {security}
      </ul>
    </section>{guide_callout}
  </div>
  </main>

{render_footer(lang_cfg, data, 'mcp')}
{script}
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

    head = render_head(lang_cfg, "support", s["title"], s["meta_description"],
                       crumbs=breadcrumbs(lang_cfg, data, "support", s["h1"]))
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
    for cfg in translations("privacy"):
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

    head = render_head(lang_cfg, "privacy", p["title"], p["meta_description"],
                       crumbs=breadcrumbs(lang_cfg, data, "privacy", p["h1"]))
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
    labels = data["reference"]["labels"]
    cta_primary = data["nav"]["download_cta"]
    cta_secondary = data["nav"]["compare"] if item["nav_active"] != "vs" else data["nav"]["faq"]
    cta_secondary_href = page_path(lang_cfg, "vs" if item["nav_active"] != "vs" else "faq")

    items = [(answer["q"], e(answer["a_plain"])) for answer in item["faq"]]
    crumbs = breadcrumbs(lang_cfg, data, page, item["h1"])
    head = render_head(lang_cfg, page, item["title"], item["meta_description"],
                       json_ld=faq_entity(items), crumbs=crumbs)

    wt_items = "\n            ".join(f"<li>{li}</li>" for li in item["choose_wt_items"])
    other_items = "\n            ".join(f"<li>{li}</li>" for li in item["choose_other_items"])

    headers = "".join(f'<th scope="col">{e(col)}</th>' for col in item["table_headers"])
    rows_html = []
    for row in comparison_rows(item, data["vs"].get("mcp_comparison")):
        cells = [f'<th scope="row">{e(row[0])}</th>'] + [f"<td>{c}</td>" for c in row[1:]]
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
        <h3>{e(question)}</h3>
        <p>{answer}</p>
      </div>"""
        for question, answer in items
    )
    related_html = "\n        ".join(
        f'<li><a href="{e(r["path"])}">{e(r["title"])}</a></li>' for r in item["related"]
    )
    return f"""{head}
<body>
{render_header(lang_cfg, data, page)}
{breadcrumb_html(crumbs)}

  <main>
  <div class="hero">
    <div class="hero-compact">
      <p class="eyebrow">{e(item['eyebrow'])}</p>
      <h1>{e(item['h1'])}</h1>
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
      {comparison_notes(item['table_note'], data)}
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
    </section>

{chr(10).join(extra_sections)}

    <section>
      <h2>{e(labels["faq"])}</h2>
      {faq_html}
    </section>

    <section>
      <h2>{e(labels["related"])}</h2>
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
        "Googlebot",
        "Applebot-Extended",
        "Bingbot",
        "Baiduspider",
        "Bytespider",
        "Sogou web spider",
        "YisouSpider",
        "360Spider",
    ]
    blocks = [f"User-agent: {bot}\nAllow: /" for bot in bots]
    return "\n\n".join(blocks) + f"\n\nSitemap: {SITE_ORIGIN}/sitemap.xml\n"


def render_sitemap(routes: list[tuple[dict, str, str | None]]) -> str:
    rows = []
    for cfg, page, modified in routes:
        links = [f'    <xhtml:link rel="alternate" hreflang="{e(lang)}" href="{e(url)}"/>'
                 for lang, url in alternates(page).items()]
        rows.extend(["  <url>", f"    <loc>{e(page_url(cfg, page))}</loc>"])
        if modified:
            rows.append(f"    <lastmod>{modified}</lastmod>")
        rows.extend([*links, "  </url>"])
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            f'<urlset xmlns="{SITEMAP_NS}" xmlns:xhtml="{XHTML_NS}">\n'
            + "\n".join(rows) + "\n</urlset>\n")


def write_sitemaps(routes: list[tuple[dict, str, str | None]]) -> None:
    groups = {name: [] for name in SITEMAP_FILES.values()}
    for cfg, page, modified in routes:
        groups[SITEMAP_FILES.get(cfg["id"], SITEMAP_FILES[None])].append((cfg, page, modified))

    index = ['<?xml version="1.0" encoding="UTF-8"?>', f'<sitemapindex xmlns="{SITEMAP_NS}">']
    for name, group in groups.items():
        (DOCS_DIR / name).write_text(render_sitemap(group), encoding="utf-8")
        index.extend(["  <sitemap>", f"    <loc>{e(SITE_ORIGIN)}/{name}</loc>"])
        latest = max((modified for _, _, modified in group if modified), default=None)
        if latest:
            index.append(f"    <lastmod>{latest}</lastmod>")
        index.append("  </sitemap>")
    index.append("</sitemapindex>")
    (DOCS_DIR / "sitemap.xml").write_text("\n".join(index) + "\n", encoding="utf-8")


def render_redirects(routes):
    redirects = {"/index": "/", "/index.html": "/"}
    for cfg, page, _ in routes:
        canonical = page_path(cfg, page)
        if canonical == "/":
            continue
        for alias in (canonical.rstrip("/"), canonical.rstrip("/") + ".html",
                      canonical + "index", canonical + "index.html"):
            redirects[alias] = canonical
    return "# Generated by scripts/build_site.py\n" + "".join(
        f"{alias} {target} 308\n" for alias, target in sorted(redirects.items())
    )


def render_article(cfg: dict, data: dict, page: str, article: dict, *, entities=()) -> str:
    labels = data["reference"]["labels"]
    crumbs = breadcrumbs(cfg, data, page, article["h1"]) if page != "home" else None
    graph = list(entities)
    kind = article.get("type", "TechArticle")
    if kind in ("Article", "TechArticle"):
        graph.append({"@type": kind, "headline": article["h1"],
                      "description": article["description"], "inLanguage": cfg["html_lang"]})
    if article.get("faq"):
        graph.append(faq_entity([(question, e(answer)) for question, answer in article["faq"]]))
    crumbs_html = breadcrumb_html(crumbs) if crumbs else ""
    head = render_head(cfg, page, article["title"], article["description"],
                       json_ld={"@graph": graph}, crumbs=crumbs)
    body = render_body(article, labels["faq"])
    related = related_section(article.get("related", []), labels["related"])
    notes = "\n    " + comparison_notes(data["site"]["comparison_note"], data) if page.startswith("vs/") else ""
    return f"""{head}
<body>
{render_header(cfg, data, page)}
{crumbs_html}
<main>
  <header class="hero"><div class="hero-compact">
    <h1>{e(article["h1"])}</h1>
    <p class="lead">{article["lead"]}</p>{notes}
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


def content_sources(cfg, page, *, longtail=False, availability=False):
    """List the page's source data and shared inputs used in its main content."""
    locale = CONTENT_DIR / f"{cfg['id']}.json"
    articles = CONTENT_DIR / "articles" / locale.name
    reference = CONTENT_DIR / "reference" / locale.name
    if longtail:
        return (LONGTAIL_FILE, locale, FACTS_FILE)
    if page == "home":
        sources = (locale, RELEASE_FILE, FACTS_FILE)
        return (*sources, CONTENT_DIR / "en.json") if cfg.get("landing") else sources
    if page == "mcp":
        return (locale, articles, reference, FACTS_FILE)
    if page in PAGES:
        return (locale, FACTS_FILE)
    if page == "guides":
        return (locale, articles)
    if page == "changelog":
        return (articles, RELEASE_FILE)
    if page == "mcp/tools" or page.startswith("mcp/tools/"):
        tool_sources = (reference, CATALOG_FILE, TOOL_NOTES_FILE, RELEASE_FILE)
        return (articles, *tool_sources) if page == "mcp/tools" else tool_sources
    if page.startswith("vs/"):
        return (articles, locale, FACTS_FILE)
    return (articles, RELEASE_FILE, FACTS_FILE) if availability else (articles, FACTS_FILE)


def build(refresh_on=None) -> int:
    editions = PageEditions(ROOT, refresh_on)
    loaded = {}
    lang_map = {cfg["id"]: cfg for cfg in LANGUAGES}
    for cfg in LANGUAGES:
        path = CONTENT_DIR / f"{cfg['id']}.json"
        if not path.exists():
            print(f"ERROR: missing content file {path}", file=sys.stderr)
            return 1
        copy = json.loads(path.read_text(encoding="utf-8"))
        data = resolve_facts(copy, copy.get("site", {}), cfg["id"])
        if not cfg.get("landing"):
            data["reference"] = json.loads((CONTENT_DIR / "reference" / path.name).read_text(encoding="utf-8"))
        loaded[cfg["id"]] = data

    catalog = json.loads(CATALOG_FILE.read_text())
    notes = json.loads(TOOL_NOTES_FILE.read_text())
    full_languages = [cfg for cfg in LANGUAGES if not cfg.get("landing")]
    articles = load_articles(CONTENT_DIR, catalog, notes, RELEASE, full_languages, loaded)
    longtail = [resolve_facts(item, loaded[item["lang"]]["site"], item["lang"])
                for item in json.loads(LONGTAIL_FILE.read_text())]
    for cfg in LANGUAGES:
        lang = cfg["id"]
        cfg["pages"] = {"home"} if cfg.get("landing") else set(PAGES) | set(articles[lang])
    for item in longtail:
        lang_map[item["lang"]]["pages"].add(item["slug"])

    routes = []
    documents = []

    def collect(cfg, page, source, metadata, **source_options):
        out = output_file(cfg, page)
        lang = cfg["id"]
        files = content_sources(cfg, page, **source_options)
        published, modified = editions.page(page_path(cfg, page), source, files, metadata)
        documents.append((out, add_dates(source, published, modified, UPDATED_LABELS[lang]), page_url(cfg, page)))
        routes.append((cfg, page, modified))

    for cfg in LANGUAGES:
        data = loaded[cfg["id"]]
        if cfg.get("landing"):
            collect(cfg, "home", render_home(cfg, data), data["home"])
        else:
            for page in PAGES:
                collect(cfg, page, RENDERERS[page](cfg, data), data[page])
    for item in longtail:
        cfg = lang_map[item["lang"]]
        page = item["slug"]
        collect(cfg, page, render_longtail(item, cfg, loaded[cfg["id"]]), item, longtail=True)
    for lang, pages in articles.items():
        cfg = lang_map[lang]
        for page, article in pages.items():
            collect(cfg, page, render_article(cfg, loaded[lang], page, article), article,
                    availability=bool(article.get("availability")))
    editions.save()
    for out, source, canonical in documents:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(source, encoding="utf-8")
        out.with_suffix(".md").write_text(render_markdown(source, canonical), encoding="utf-8")
    (DOCS_DIR / "robots.txt").write_text(render_robots(), encoding="utf-8")
    write_sitemaps(routes)
    (DOCS_DIR / "_redirects").write_text(render_redirects(routes), encoding="utf-8")
    render_llms(DOCS_DIR, SITE_ORIGIN, loaded, articles, catalog, notes, longtail, LANGUAGES, store_url)
    print(f"Generated {len(routes)} HTML/Markdown page pairs, sitemap index and children, robots and localized LLM indexes.")
    return 0


if __name__ == "__main__":
    from datetime import date

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--refresh-dates", type=date.fromisoformat,
                        help="Record the supplied date for added or substantially changed pages (YYYY-MM-DD)")
    args = parser.parse_args()
    raise SystemExit(build(args.refresh_dates.isoformat() if args.refresh_dates else None))
