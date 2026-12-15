from datetime import datetime

import pytest
from fastapi.testclient import TestClient

from korea_news.db import Article, get_session
from korea_news.main import app


@pytest.fixture
def client(session_factory):
    with session_factory() as session:
        session.add_all(
            [
                Article(
                    url="https://e.kr/1",
                    title="대통령이 국회 연설",
                    summary="",
                    source="A",
                    category="politics",
                    published_at=datetime(2026, 12, 15, 1),
                    collected_at=datetime(2026, 12, 15, 1),
                ),
                Article(
                    url="https://e.kr/2",
                    title="코스피 상승 마감",
                    summary="반도체 강세",
                    source="B",
                    category="economy",
                    published_at=datetime(2026, 12, 15, 2),
                    collected_at=datetime(2026, 12, 15, 2),
                ),
            ]
        )
        session.commit()

    def override():
        with session_factory() as s:
            yield s

    app.dependency_overrides[get_session] = override
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()


def test_index_lists_all_articles(client):
    body = client.get("/").text
    assert "대통령이 국회 연설" in body and "코스피 상승 마감" in body


def test_category_filters(client):
    body = client.get("/category/economy").text
    assert "코스피" in body and "대통령" not in body
    assert client.get("/category/nope").status_code == 404


def test_search_matches_substring_in_title_and_summary(client):
    assert "대통령이 국회 연설" in client.get("/search", params={"q": "대통령"}).text
    assert "코스피" in client.get("/search", params={"q": "반도체"}).text
    body = client.get("/search", params={"q": "대통령", "category": "economy"}).text
    assert "검색 결과가 없습니다" in body
