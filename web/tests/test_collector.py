from datetime import datetime

from sqlalchemy import func, select

from korea_news.collector import clean_text, parse_feed, save_new
from korea_news.config import Feed
from korea_news.db import Article

RSS = """<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0"><channel><title>테스트</title>
<item>
  <title>&lt;b&gt;국회&lt;/b&gt; 예산안 통과</title>
  <link>https://example.kr/1</link>
  <description><![CDATA[<p>국회가   본회의에서 예산안을 의결했다.</p>]]></description>
  <pubDate>Tue, 15 Dec 2026 09:00:00 +0900</pubDate>
</item>
<item><title>링크 없는 기사</title></item>
</channel></rss>""".encode()

FEED = Feed("테스트일보", "politics", "https://example.kr/rss")


def test_clean_text_strips_html_and_truncates():
    assert clean_text("<p>가&amp;나   다</p>") == "가&나 다"
    assert clean_text("가나다라마", limit=3) == "가나다…"


def test_parse_feed_skips_entries_without_link_and_converts_time_to_utc():
    [article] = parse_feed(FEED, RSS)
    assert article.title == "국회 예산안 통과"
    assert article.summary == "국회가 본회의에서 예산안을 의결했다."
    assert article.category == "politics"
    assert article.published_at == datetime(2026, 12, 15, 0, 0)


def test_save_new_ignores_known_urls(session_factory):
    with session_factory() as session:
        assert save_new(session, parse_feed(FEED, RSS)) == 1
        assert save_new(session, parse_feed(FEED, RSS)) == 0
        assert session.scalar(select(func.count()).select_from(Article)) == 1
