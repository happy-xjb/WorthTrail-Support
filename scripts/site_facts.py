"""Product values shared by published copy, app offers and reference documents."""

import json
import re
from pathlib import Path

FACTS = json.loads((Path(__file__).resolve().parents[1] / "content/site-facts.json").read_text())
SITE_ORIGIN = FACTS["origin"]
APP_STORE_URL = FACTS["appStoreUrl"]
STOREFRONTS = FACTS["storefronts"]
MCP = FACTS["mcp"]
MAC_ENDPOINT = f'http://{MCP["macHost"]}:{MCP["port"]}{MCP["path"]}'
# Add official GitHub, Product Hunt, AlternativeTo or X URLs to officialProfiles
# in content/site-facts.json after confirming that each page is public and live.
SAME_AS_URLS = [APP_STORE_URL, *FACTS["officialProfiles"]]
FACT_TOKEN = re.compile(r"__FACT_([A-Za-z0-9]+(?:_[A-Za-z0-9]+)*)__")


def offer_region(lang):
    return "CN" if lang == "zh-Hans" else "US"


def price(plan, region):
    storefront = STOREFRONTS[region]
    return storefront["symbol"] + storefront["prices"][plan]


def resolve_facts(value, copy, lang):
    """Keep translated sentences in the locale and substitute only shared values."""
    region = offer_region(lang)
    replacements = {
        "LANGUAGES": FACTS["appLanguages"],
        "FREE_LIMIT": FACTS["freeItemLimit"],
        "MAC_ENDPOINT": MAC_ENDPOINT,
        "MAC_HOST": MCP["macHost"],
        "MCP_PORT": MCP["port"],
        "MCP_PATH": MCP["path"],
        "MCP_TOKEN": MCP["tokenPlaceholder"],
        "MCP_TRANSPORT": MCP["transport"],
        **{f"PRICE_{plan.upper()}": price(plan, region) for plan in STOREFRONTS[region]["prices"]},
        **{key: f"US${amount}" for key, amount in FACTS["comparisonPrices"].items()},
    }
    if "pricing_note" in copy:
        replacements["PRICING_NOTE"] = copy["pricing_note"]

    def substitute(item):
        if isinstance(item, dict):
            return {key: substitute(child) for key, child in item.items()}
        if isinstance(item, list):
            return [substitute(child) for child in item]
        if isinstance(item, str):
            return FACT_TOKEN.sub(lambda match: str(replacements[match[1]]), item)
        return item

    return substitute(value)


def software_offers(names, region):
    storefront = STOREFRONTS[region]
    currency = storefront["currency"]
    offers = []
    for (plan, amount), name in zip(storefront["prices"].items(), names, strict=True):
        offer = {
            "@type": "Offer",
            "@id": f"{SITE_ORIGIN}/#offer-{region.lower()}-{plan}",
            "name": name,
            "price": amount,
            "priceCurrency": currency,
            "eligibleRegion": {"@type": "Country", "name": region},
            "url": APP_STORE_URL.replace(".com/", f".com/{region.lower()}/"),
        }
        if duration := FACTS["billingDurations"].get(plan):
            offer["priceSpecification"] = {
                "@type": "UnitPriceSpecification", "price": amount, "priceCurrency": currency,
                "billingDuration": duration,
            }
        offers.append(offer)
    return offers
