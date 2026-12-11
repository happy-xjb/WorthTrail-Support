"""Track significant page edits without changing dates on every deploy."""

from datetime import date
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


class PageEditions:
    def __init__(self, root, refresh_on):
        self.root = root
        self.file = root / "content/page-editions.json"
        self.prior = json.loads(self.file.read_text()) if self.file.exists() else {}
        self.current = {}
        self.refresh_on = refresh_on

    def page(self, route, output, source):
        digest = fingerprint(source)
        previous = self.prior.get(route)
        if previous and previous["sha256"] == digest:
            edition = previous
        elif self.refresh_on is None:
            raise ValueError(f"Page content changed at {route}. Run build_site.py --refresh-dates YYYY-MM-DD.")
        elif previous:
            edition = self.record(previous["published"], self.refresh_on, digest)
        else:
            relative = output.relative_to(self.root)
            history = self.git("log", "--format=%as", "--", str(relative)).splitlines()
            committed = self.git("show", f"HEAD:{relative.as_posix()}") if history else ""
            modified = history[0] if committed and fingerprint(committed) == digest else self.refresh_on
            edition = self.record(history[-1] if history else self.refresh_on, modified, digest)
        self.current[route] = edition
        return edition

    @staticmethod
    def record(published, modified, digest):
        if date.fromisoformat(modified) < date.fromisoformat(published):
            raise ValueError(f"Page update {modified} precedes publication {published}")
        return {"published": published, "modified": modified, "sha256": digest}

    def git(self, *args):
        return subprocess.run(["git", *args], cwd=self.root, capture_output=True, text=True, check=True).stdout

    def save(self):
        if self.refresh_on is not None:
            self.file.write_text(json.dumps(self.current, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        elif self.current != self.prior:
            raise ValueError("Page routes changed. Refresh page dates to update the edition manifest.")


def add_dates(source, edition, label):
    """Add the same saved content dates to the visible page and JSON-LD."""
    published = edition["published"]
    modified = edition["modified"]
    marker = '<script type="application/ld+json">'
    before, tail = source.split(marker, 1)
    raw_graph, after = tail.split("</script>", 1)
    graph = json.loads(raw_graph)
    for node in graph["@graph"]:
        if node["@type"] in ("Article", "TechArticle", "FAQPage", "WebPage"):
            node.update(datePublished=published, dateModified=modified)
    ld = json.dumps(graph, ensure_ascii=False, indent=2).replace("<", "\\u003c")
    visible = f'<p class="page-updated container-narrow">{label} <time datetime="{modified}">{modified}</time></p>'
    after = after.replace("__EDITION_MONTH__", modified[:7])
    return before + marker + ld + "</script>" + after.replace("</main>", f"{visible}\n</main>", 1)
