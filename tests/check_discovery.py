"""Check public discovery metadata in a production Jekyll build."""

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree

site = Path(sys.argv[1] if len(sys.argv) > 1 else "_site")
sitemap = ElementTree.parse(site / "sitemap.xml")
urls = sitemap.findall(".//{*}loc")
canonicals = {entry.text for entry in urls}
assert len(canonicals) == len(urls), "Duplicate sitemap URLs"

articles = set()
for url in canonicals:
    path = urlsplit(url).path
    output = site / path.lstrip("/")
    if path.endswith("/"):
        output /= "index.html"
    html = output.read_text()
    assert re.findall(r'<link rel="canonical" href="([^"]+)"', html) == [url], url
    assert 'content="noindex' not in html, url
    entities = [
        json.loads(value)
        for value in re.findall(r'<script type="application/ld\+json">(.*?)</script>', html, re.S)
    ]
    page = entities[0]
    assert page["url"] == url, url
    if path == "/":
        website = next(entity for entity in entities if entity["@type"] == "WebSite")
        assert page["isPartOf"]["@id"] == website["@id"]
    if page["@type"] == "BlogPosting":
        articles.add(url)
        assert page["mainEntityOfPage"] == url, url
        assert page["datePublished"] and page["author"]["name"], url
    elif path == "/" or re.fullmatch(r"/page\d+/", path):
        assert len(re.findall(r"<h1[\s>]", html)) == 1, url

guide = (site / "llms.txt").read_text()
guide_links = re.findall(
    r"^- \[(?:\\.|[^\[\]\\])*\]\(([^)]+)\): Published \d{4}-\d{2}-\d{2}\.",
    guide,
    re.M,
)
assert articles, "No indexable articles found"
assert set(guide_links) == articles and len(guide_links) == len(articles), "Article guide differs from sitemap"

feed = ElementTree.parse(site / "feed.xml")
feed_links = {link.get("href") for link in feed.findall(".//{*}entry/{*}link[@rel='alternate']")}
assert feed_links and feed_links <= canonicals, "Atom entries should use canonical URLs"

robots = (site / "robots.txt").read_text()
home = next(url for url in canonicals if urlsplit(url).path == "/")
assert f"Sitemap: {home}sitemap.xml" in robots.splitlines()
assert 'content="noindex' in (site / "404.html").read_text()
assert not any((site / name).exists() for name in ("docs", "tests", "scripts", "README.md"))
print(f"Verified {len(canonicals)} canonical pages and {len(articles)} articles.")
