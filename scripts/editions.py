"""Track significant page edits without changing dates on every deploy."""

from datetime import date, datetime, timezone
from hashlib import sha256
import json
import re
import subprocess


def main_content(source):
    return source.split("<main", 1)[1].split(">", 1)[1].split("</main>", 1)[0]


def fingerprint(source):
    metadata = re.findall(r'<title>.*?</title>|<meta name="description" [^>]+>', source)
    content = "\n".join([*metadata, main_content(source)])
    return sha256(content.encode("utf-8")).hexdigest()


def utc_content_date(value):
    """Accept an explicit calendar date or an ISO timestamp with a UTC offset."""
    if not isinstance(value, str) or not re.match(r"^\d{4}-\d{2}-\d{2}(?:T|$)", value):
        return None
    try:
        if len(value) == 10:
            day = date.fromisoformat(value)
        else:
            if value.endswith("Z"):
                value = value[:-1] + "+00:00"
            timestamp = datetime.fromisoformat(value)
            if timestamp.utcoffset() is None:
                return None
            day = timestamp.astimezone(timezone.utc).date()
    except (ValueError, OverflowError):
        return None
    return day.isoformat() if day <= datetime.now(timezone.utc).date() else None


def getPageLastModUTC(root, content_files, *metadata):
    """Resolve a page's explicit edit date, then the latest content commit."""
    for entry in metadata:
        for field in ("updatedAt", "dateModified"):
            if modified := utc_content_date(entry.get(field)):
                return modified
    if not content_files:
        return None

    def git(*args):
        return subprocess.run(["git", *args], cwd=root, capture_output=True, text=True, check=True).stdout

    try:
        # A shallow boundary can look like a commit that added every source file.
        if git("rev-parse", "--is-shallow-repository", "--show-prefix").splitlines() != ["false", ""]:
            return None
        paths = [path.relative_to(root).as_posix() for path in content_files]
        return utc_content_date(git("log", "-1", "--format=%cI", "--", *paths).strip())
    except (OSError, subprocess.CalledProcessError):
        return None


class PageEditions:
    def __init__(self, root, refresh_on):
        self.root = root
        self.file = root / "content/page-editions.json"
        self.prior = json.loads(self.file.read_text()) if self.file.exists() else {}
        self.current = {}
        self.refresh_on = utc_content_date(refresh_on)
        if refresh_on is not None and self.refresh_on is None:
            raise ValueError("The editorial update date must be a valid, non-future UTC date.")

    def page(self, route, source, content_files, metadata):
        digest = fingerprint(source)
        previous = self.prior.get(route, {})
        published = utc_content_date(previous.get("published"))
        editorial = previous if previous.get("sha256") == digest else {}
        if not editorial and self.refresh_on is not None:
            published = published or self.refresh_on
            if self.refresh_on < published:
                raise ValueError(f"Page update {self.refresh_on} precedes publication {published} at {route}")
            editorial = {"published": published, "dateModified": self.refresh_on, "sha256": digest}
        if editorial:
            self.current[route] = editorial
        modified = getPageLastModUTC(self.root, content_files, metadata, editorial)
        return published, modified

    def save(self):
        if self.refresh_on is not None:
            self.file.write_text(json.dumps(self.current, indent=2, sort_keys=True) + "\n", encoding="utf-8")


def add_dates(source, published, modified, label):
    """Add the same verified content dates to the visible page and JSON-LD."""
    marker = '<script type="application/ld+json">'
    before, tail = source.split(marker, 1)
    raw_graph, after = tail.split("</script>", 1)
    graph = json.loads(raw_graph)
    for node in graph["@graph"]:
        if node["@type"] in ("Article", "TechArticle", "FAQPage", "WebPage"):
            if published and (not modified or published <= modified):
                node["datePublished"] = published
            if modified:
                node["dateModified"] = modified
    ld = json.dumps(graph, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    if modified:
        visible = f'<p class="page-updated container-narrow">{label} <time datetime="{modified}">{modified}</time></p>'
        after = after.replace("</main>", f"{visible}\n</main>", 1).replace("__EDITION_MONTH__", modified[:7])
    else:
        after = re.sub(r'[ \t]*<p class="comparison-updated">[^\n]*</p>\n', "", after)
    return before + marker + ld + "</script>" + after
