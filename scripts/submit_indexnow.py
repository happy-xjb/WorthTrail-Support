#!/usr/bin/env python3
"""Submit worthtrail.app URLs to IndexNow (Bing, Yandex, Seznam, Naver, etc.).

Zero external dependencies. Reads all page URLs from the local sitemap index by default.

Usage:
  python3 scripts/submit_indexnow.py              # submit all URLs from sitemap.xml
  python3 scripts/submit_indexnow.py --dry-run    # preview payload without submitting
  python3 scripts/submit_indexnow.py --wait 60    # wait up to 60s for key file deployment
  python3 scripts/submit_indexnow.py https://worthtrail.app/ https://worthtrail.app/vs/kubera/
"""

from __future__ import annotations

import argparse
import http.client
import json
import pathlib
import sys
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit

ROOT = pathlib.Path(__file__).resolve().parent.parent
DOCS_DIR = ROOT / "docs"
SITEMAP_PATH = DOCS_DIR / "sitemap.xml"

HOST = "worthtrail.app"
INDEXNOW_KEY = "39e536743cc3090292496efe176ccfa6"
KEY_LOCATION = f"https://{HOST}/{INDEXNOW_KEY}.txt"
ENDPOINT = "https://api.indexnow.org/indexnow"
USER_AGENT = "WorthTrail-IndexNow/1.0"


def load_sitemap_urls() -> list[str]:
    ns = "{http://www.sitemaps.org/schemas/sitemap/0.9}"
    root = ET.parse(SITEMAP_PATH).getroot()
    if root.tag == ns + "sitemapindex":
        urlsets = []
        for entry in root.findall(f"{ns}sitemap/{ns}loc"):
            loc = urlsplit(entry.text or "")
            name = loc.path.removeprefix("/")
            if (loc.scheme != "https" or loc.netloc != HOST or loc.query or loc.fragment
                    or "/" in name or not name.endswith(".xml")):
                raise ValueError(f"Expected a local sitemap file at {entry.text!r}")
            urlsets.append(ET.parse(DOCS_DIR / name).getroot())
    else:
        urlsets = [root]
    if any(urlset.tag != ns + "urlset" for urlset in urlsets):
        raise ValueError("Expected a sitemap urlset")
    return [el.text.strip() for urlset in urlsets
            for el in urlset.findall(f"{ns}url/{ns}loc") if el.text]


def verify_key_live(wait_seconds: int) -> bool:
    deadline = time.monotonic() + max(0, wait_seconds)
    while True:
        try:
            req = urllib.request.Request(KEY_LOCATION, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=10) as resp:
                body = resp.read().decode("utf-8", errors="replace").strip()
                if resp.status == 200 and body == INDEXNOW_KEY:
                    return True
        except (OSError, http.client.HTTPException) as error:
            print(f"IndexNow key check failed ({type(error).__name__}).", file=sys.stderr)
        if time.monotonic() >= deadline:
            return False
        time.sleep(5)


def submit(urls: list[str]) -> tuple[int, str]:
    payload = {
        "host": HOST,
        "key": INDEXNOW_KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=data,
        method="POST",
        headers={
            "Content-Type": "application/json; charset=utf-8",
            "User-Agent": USER_AGENT,
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=20) as resp:
            return resp.status, resp.read().decode("utf-8", errors="replace").strip()
    except urllib.error.HTTPError as err:
        return err.code, err.read().decode("utf-8", errors="replace").strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Submit WorthTrail URLs to IndexNow.")
    parser.add_argument("urls", nargs="*", help="Specific URLs to submit (defaults to all page URLs in the local sitemaps).")
    parser.add_argument("--dry-run", action="store_true", help="Print payload summary without sending HTTP request.")
    parser.add_argument("--wait", type=int, default=0, help="Seconds to wait for the live key file to return HTTP 200.")
    parser.add_argument("--skip-key-check", action="store_true", help="Skip checking whether keyLocation is live.")
    args = parser.parse_args()

    local_key = DOCS_DIR / f"{INDEXNOW_KEY}.txt"
    if not local_key.exists() or local_key.read_text(encoding="utf-8").strip() != INDEXNOW_KEY:
        print(f"ERROR: local key file missing or mismatched: {local_key}", file=sys.stderr)
        return 1

    urls = args.urls if args.urls else load_sitemap_urls()
    if not urls:
        print("ERROR: no URLs to submit.", file=sys.stderr)
        return 1

    if args.dry_run:
        print(f"[DRY RUN] Endpoint:    {ENDPOINT}")
        print(f"[DRY RUN] Host:        {HOST}")
        print(f"[DRY RUN] KeyLocation: {KEY_LOCATION}")
        print(f"[DRY RUN] URL count:   {len(urls)}")
        for u in urls[:10]:
            print(f"  - {u}")
        if len(urls) > 10:
            print(f"  ... ({len(urls) - 10} more)")
        return 0

    if not args.skip_key_check and not verify_key_live(args.wait):
        print(
            "ERROR: the deployed IndexNow verification file could not be verified. "
            "Deploy docs/ first, or re-run with --wait 60.",
            file=sys.stderr,
        )
        return 1

    status, body = submit(urls)
    if status in (200, 202):
        print(f"IndexNow accepted {len(urls)} URLs (HTTP {status}).")
        return 0

    print(f"IndexNow failed (HTTP {status}): {body}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
