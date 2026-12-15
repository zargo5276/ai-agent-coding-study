"""Fetch the RSS feeds in config.FEEDS and store new articles.

Only the title, a short summary and the link are stored; the full text stays
on the outlet's site, which the UI links to.
"""

import html
import logging
import re
from calendar import timegm
from datetime import UTC, datetime

import feedparser
import httpx
from sqlalchemy import select
from sqlalchemy.orm import Session

from korea_news.config import FEEDS, Feed
from korea_news.db import Article, SessionLocal

log = logging.getLogger(__name__)

SUMMARY_MAX_CHARS = 300
_TAG_RE = re.compile(r"<[^>]+>")
_SPACE_RE = re.compile(r"\s+")
USER_AGENT = "Mozilla/5.0 (compatible; korea-news-aggregator/0.1)"


def clean_text(raw: str, limit: int | None = None) -> str:
    """Strip HTML tags and entities and collapse whitespace."""
    text = _SPACE_RE.sub(" ", html.unescape(_TAG_RE.sub(" ", raw or ""))).strip()
    if limit and len(text) > limit:
        text = text[:limit].rstrip() + "…"
    return text


def entry_published_at(entry) -> datetime:
    """Published time as naive UTC; falls back to now when the feed omits it."""
    for key in ("published_parsed", "updated_parsed"):
        parsed = entry.get(key)
        if parsed:
            return datetime.fromtimestamp(timegm(parsed), UTC).replace(tzinfo=None)
    return datetime.now(UTC).replace(tzinfo=None)


def parse_feed(feed: Feed, content: bytes) -> list[Article]:
    parsed = feedparser.parse(content)
    now = datetime.now(UTC).replace(tzinfo=None)
    articles = []
    for entry in parsed.entries:
        url = (entry.get("link") or "").strip()
        title = clean_text(entry.get("title", ""))
        if not url or not title:
            continue
        articles.append(
            Article(
                url=url,
                title=title,
                summary=clean_text(entry.get("summary", ""), SUMMARY_MAX_CHARS),
                source=feed.source,
                category=feed.category,
                published_at=entry_published_at(entry),
                collected_at=now,
            )
        )
    return articles


def save_new(session: Session, articles: list[Article]) -> int:
    """Insert articles whose URL is not stored yet. Returns how many were added."""
    unique = {a.url: a for a in articles}
    if not unique:
        return 0
    existing = set(session.scalars(select(Article.url).where(Article.url.in_(unique))))
    new = [a for url, a in unique.items() if url not in existing]
    session.add_all(new)
    session.commit()
    return len(new)


def collect_all() -> int:
    """Fetch every feed once. A failing feed is logged and skipped."""
    total = 0
    with httpx.Client(timeout=10, follow_redirects=True, headers={"User-Agent": USER_AGENT}) as client:
        for feed in FEEDS:
            try:
                response = client.get(feed.url)
                response.raise_for_status()
                articles = parse_feed(feed, response.content)
                with SessionLocal() as session:
                    added = save_new(session, articles)
                total += added
                log.info("%s/%s: %d entries, %d new", feed.source, feed.category, len(articles), added)
            except Exception:
                log.exception("Failed to collect %s (%s)", feed.source, feed.url)
    return total


def main() -> None:
    """CLI entry point: `uv run collect`."""
    from korea_news.db import init_db

    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
    init_db()
    print(f"새 기사 {collect_all()}건 저장")
