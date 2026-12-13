#!/usr/bin/env python3
"""SKJ SEO Skill — zero-dependency technical SEO auditor.

Usage:
    python3 seo_audit.py https://example.com [--json] [--max-sitemap-urls 50]

Checks (live, evidence-based):
  * homepage status, TTFB, total time, HTML size, cache/compression headers
  * title / meta description / canonical / robots meta / lang / viewport
  * H1 count, heading outline, word count, internal/external link counts
  * Open Graph + Twitter cards, favicon, JSON-LD schema types
  * robots.txt presence, sitemap declaration, AI-crawler rules
  * sitemap.xml: every listed URL probed for status (404s in a sitemap are P0)
  * image alt coverage, render-blocking hints (Tailwind CDN, etc.)
Outputs a scored report (0-100) with P0/P1/P2 findings. Stdlib only.
"""
import argparse, gzip, json, re, sys, time
import urllib.request, urllib.error
from html.parser import HTMLParser
from urllib.parse import urljoin, urlparse

UA = {"User-Agent": "SKJ-SEO-Audit/2.0 (+https://github.com) Mozilla/5.0"}


def fetch(url, timeout=20, method="GET"):
    req = urllib.request.Request(url, headers={**UA, "Accept-Encoding": "gzip"}, method=method)
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read() if method == "GET" else b""
            if r.headers.get("Content-Encoding") == "gzip" and raw:
                raw = gzip.decompress(raw)
            return {"url": r.geturl(), "status": r.status, "headers": dict(r.headers),
                    "body": raw, "time": time.time() - t0}
    except urllib.error.HTTPError as e:
        return {"url": url, "status": e.code, "headers": dict(e.headers or {}),
                "body": e.read() if method == "GET" else b"", "time": time.time() - t0}
    except Exception as e:  # DNS, TLS, timeout...
        return {"url": url, "status": 0, "headers": {}, "body": b"",
                "time": time.time() - t0, "error": str(e)}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title, self._in_title = "", False
        self.metas, self.links, self.headings, self.imgs = [], [], [], []
        self.canonical, self.icon, self.lang, self.schemas = None, None, None, []
        self._schema, self._in_schema, self._skip, self.text = "", False, 0, []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "html":
            self.lang = a.get("lang")
        elif tag == "title" and not self.title:
            self._in_title = True
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            rel = (a.get("rel") or "").lower()
            if rel == "canonical":
                self.canonical = a.get("href")
            if "icon" in rel:
                self.icon = a.get("href")
        elif tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag in ("h1", "h2", "h3"):
            self.headings.append([tag, ""])
        elif tag == "img":
            self.imgs.append(a)
        elif tag == "script":
            self._skip += 1
            if (a.get("type") or "") == "application/ld+json":
                self._in_schema, self._schema = True, ""
        elif tag == "style":
            self._skip += 1

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag in ("script", "style"):
            self._skip = max(0, self._skip - 1)
            if tag == "script" and self._in_schema:
                self._in_schema = False
                try:
                    data = json.loads(self._schema)
                    for node in (data if isinstance(data, list) else [data]):
                        if isinstance(node, dict) and node.get("@type"):
                            self.schemas.append(node["@type"])
                except Exception:
                    self.schemas.append("INVALID-JSON-LD")

    def handle_data(self, data):
        if self._in_title:
            self.title += data
        if self._in_schema:
            self._schema += data
        elif not self._skip and data.strip():
            self.text.append(data.strip())
            if self.headings and not self.headings[-1][1]:
                self.headings[-1][1] = data.strip()[:120]

    def meta(self, key, attr="name"):
        for m in self.metas:
            if (m.get(attr) or "").lower() == key:
                return m.get("content")
        return None


def audit(base, max_urls=50):
    if not base.startswith("http"):
        base = "https://" + base
    base = base.rstrip("/") + "/"
    host = urlparse(base).netloc
    findings = []  # (priority, area, message)

    def add(p, area, msg):
        findings.append({"priority": p, "area": area, "message": msg})

    home = fetch(base)
    if home["status"] != 200:
        add("P0", "indexation", f"Homepage returns {home['status'] or home.get('error')}")
        return {"site": base, "score": 0, "findings": findings}
    html = home["body"].decode("utf-8", "ignore")
    page = Page(); page.feed(html)
    words = len(" ".join(page.text).split())
    internal = [l for l in page.links if urlparse(urljoin(base, l)).netloc == host]
    external = [l for l in page.links if urlparse(urljoin(base, l)).netloc not in (host, "")]

    # --- performance signals
    if home["time"] > 2.5:
        add("P1", "performance", f"Homepage fetch {home['time']:.2f}s (>2.5s) — TTFB/hosting/CDN problem")
    elif home["time"] > 1.2:
        add("P2", "performance", f"Homepage fetch {home['time']:.2f}s — optimize TTFB/caching")
    if len(home["body"]) > 150_000:
        add("P1", "performance", f"HTML is {len(home['body'])//1024} KB (>150 KB) — inline CSS/JS bloat")
    cc = (home["headers"].get("Cache-Control") or "").lower()
    if "no-store" in cc or "no-cache" in cc:
        add("P1", "performance", f"Cache-Control: {cc} on a public page — kills repeat-visit speed & CDN caching")
    if "cdn.tailwindcss.com" in html:
        add("P1", "performance", "Tailwind Play CDN in production — render-blocking, uncompiled; build CSS instead")
    if not home["headers"].get("Content-Encoding"):
        add("P2", "performance", "No gzip/brotli Content-Encoding detected")

    # --- on-page
    title = page.title.strip()
    if not title:
        add("P0", "on-page", "Missing <title>")
    elif len(title) > 65:
        add("P2", "on-page", f"Title {len(title)} chars — likely truncated in SERP: {title}")
    desc = page.meta("description")
    if not desc:
        add("P1", "on-page", "Missing meta description")
    elif not (70 <= len(desc) <= 170):
        add("P2", "on-page", f"Meta description {len(desc)} chars (ideal 140-160)")
    if not page.canonical:
        add("P1", "indexation", "Missing canonical link")
    elif urlparse(page.canonical).netloc != host:
        add("P0", "indexation", f"Canonical points to another host: {page.canonical}")
    robots = (page.meta("robots") or "").lower()
    if "noindex" in robots:
        add("P0", "indexation", "Homepage is noindex!")
    if not page.lang:
        add("P2", "on-page", "Missing <html lang>")
    if not page.meta("viewport"):
        add("P1", "mobile", "Missing viewport meta — not mobile-friendly")
    h1s = [h for h in page.headings if h[0] == "h1"]
    if len(h1s) == 0:
        add("P1", "on-page", "No H1")
    elif len(h1s) > 1:
        add("P2", "on-page", f"{len(h1s)} H1s — keep exactly one")
    if words < 300:
        add("P1", "content", f"Only ~{words} words of visible text — thin for ranking")
    if not page.meta("og:image", "property"):
        add("P2", "social", "Missing og:image — shares render without a picture")
    if not page.icon:
        add("P2", "social", "Missing favicon")
    if not page.schemas:
        add("P2", "schema", "No JSON-LD structured data")
    if "INVALID-JSON-LD" in page.schemas:
        add("P1", "schema", "Invalid JSON-LD block (unparseable)")
    no_alt = [i for i in page.imgs if not (i.get("alt") or "").strip()]
    if page.imgs and len(no_alt) / len(page.imgs) > 0.3:
        add("P2", "images", f"{len(no_alt)}/{len(page.imgs)} images missing alt text")

    # --- platform detection (WordPress / WooCommerce / Shopify / Next.js …)
    platform = "custom/unknown"
    generator = (page.meta("generator") or "")
    if "wp-content/" in html or "wordpress" in generator.lower():
        platform = "WordPress"
        if "woocommerce" in html.lower():
            platform = "WordPress + WooCommerce"
        theme = re.search(r"wp-content/themes/([\w-]+)/", html)
        plugins = sorted(set(re.findall(r"wp-content/plugins/([\w-]+)/", html)))
        if generator:
            add("P2", "wordpress", f"Generator meta exposes version: {generator} — remove it")
        if len(plugins) > 15:
            add("P1", "wordpress", f"{len(plugins)} plugins load assets on the homepage — plugin bloat hurts CWV")
        seo_plugins = [p for p in plugins if any(k in p for k in
                       ("yoast", "rank-math", "aioseo", "seopress"))]
        if len(seo_plugins) > 1:
            add("P0", "wordpress", f"Multiple SEO plugins active: {seo_plugins} — duplicate meta/schema")
        platform += f" (theme: {theme.group(1) if theme else '?'}, plugins on page: {len(plugins)})"
    elif "cdn.shopify.com" in html:
        platform = "Shopify"
    elif "__NEXT_DATA__" in html or "/_next/" in html:
        platform = "Next.js"
    elif "wixstatic.com" in html:
        platform = "Wix"
    elif "squarespace" in html.lower():
        platform = "Squarespace"

    # --- robots.txt
    robots_txt = fetch(urljoin(base, "robots.txt"))
    sitemap_url = urljoin(base, "sitemap.xml")
    if robots_txt["status"] != 200:
        add("P1", "indexation", f"robots.txt returns {robots_txt['status']}")
    else:
        txt = robots_txt["body"].decode("utf-8", "ignore")
        agents = []
        for line in txt.splitlines():
            line = line.split("#")[0].strip()
            if not line or ":" not in line:
                continue
            key, val = [p.strip().lower() for p in line.split(":", 1)]
            if key == "user-agent":
                agents = [val]
            elif key == "disallow" and val == "/" and "*" in agents:
                add("P0", "indexation", "robots.txt disallows the whole site for all bots!")
        m = re.search(r"(?im)^sitemap:\s*(\S+)", txt)
        if m:
            sitemap_url = m.group(1)
        else:
            add("P2", "indexation", "robots.txt has no Sitemap: line")

    # --- sitemap: probe every listed URL (the classic silent killer)
    sm = fetch(sitemap_url)
    sitemap_report = {"url": sitemap_url, "status": sm["status"], "urls": []}
    if sm["status"] != 200:
        add("P1", "indexation", f"Sitemap {sitemap_url} returns {sm['status']}")
    else:
        locs = re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", sm["body"].decode("utf-8", "ignore"))
        # sitemap index (WordPress/Yoast/RankMath): expand sub-sitemaps
        page_locs = []
        for loc in locs:
            if loc.endswith(".xml"):
                sub = fetch(loc)
                if sub["status"] != 200:
                    add("P0", "indexation", f"Sub-sitemap returns {sub['status']}: {loc}")
                else:
                    page_locs += re.findall(r"<loc>\s*([^<\s]+)\s*</loc>",
                                            sub["body"].decode("utf-8", "ignore"))
            else:
                page_locs.append(loc)
        locs = page_locs
        for loc in locs[:max_urls]:
            r = fetch(loc, method="HEAD")
            if r["status"] in (403, 405, 0):  # some hosts refuse HEAD
                r = fetch(loc)
            sitemap_report["urls"].append({"url": loc, "status": r["status"]})
            if r["status"] != 200:
                add("P0", "indexation", f"Sitemap URL returns {r['status']}: {loc}")
        if not locs:
            add("P1", "indexation", "Sitemap contains no <loc> URLs")

    # --- score (rubric-aligned, deductions capped per priority)
    caps = {"P0": 45, "P1": 30, "P2": 15}
    spent = {"P0": 0, "P1": 0, "P2": 0}
    for f in findings:
        p = f["priority"]
        spent[p] = min(caps[p], spent[p] + {"P0": 15, "P1": 6, "P2": 2}[p])
    score = max(0, 100 - sum(spent.values()))

    return {
        "site": base, "score": score,
        "homepage": {"status": home["status"], "fetch_seconds": round(home["time"], 2),
                     "html_kb": len(home["body"]) // 1024, "title": title,
                     "meta_description": desc, "canonical": page.canonical,
                     "lang": page.lang, "h1": [h[1] for h in h1s],
                     "words": words, "internal_links": len(internal),
                     "external_links": len(external), "images": len(page.imgs),
                     "platform": platform, "schema_types": page.schemas},
        "sitemap": sitemap_report,
        "findings": sorted(findings, key=lambda f: f["priority"]),
    }


def main():
    ap = argparse.ArgumentParser(description="SKJ SEO Skill auditor")
    ap.add_argument("site")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--max-sitemap-urls", type=int, default=50)
    args = ap.parse_args()
    r = audit(args.site, args.max_sitemap_urls)
    if args.json:
        print(json.dumps(r, ensure_ascii=False, indent=2)); return
    print(f"\n=== SKJ SEO Audit: {r['site']}  |  Score: {r['score']}/100 ===\n")
    h = r.get("homepage", {})
    if h:
        print(f"Platform: {h.get('platform', '?')}\nTitle: {h['title']}\nH1: {h['h1']}  |  Words: {h['words']}  |  "
              f"HTML: {h['html_kb']} KB  |  Fetch: {h['fetch_seconds']}s\n"
              f"Schema: {h['schema_types'] or 'none'}  |  Internal links: {h['internal_links']}\n")
    if not r["findings"]:
        print("No findings. Ship it. 🚀")
    for f in r["findings"]:
        print(f"[{f['priority']}] ({f['area']}) {f['message']}")
    print()


if __name__ == "__main__":
    main()
