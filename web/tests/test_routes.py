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


def titles(response):
    return [item["title"] for item in response.json()["items"]]


def test_categories_in_navigation_order(client):
    labels = [c["label"] for c in client.get("/api/categories").json()]
    assert labels == ["정치", "경제", "사회", "문화"]


def test_articles_lists_newest_first(client):
    body = client.get("/api/articles").json()
    assert body["total"] == 2 and body["pages"] == 1
    assert titles(client.get("/api/articles")) == ["코스피 상승 마감", "대통령이 국회 연설"]


def test_published_at_is_marked_utc(client):
    item = client.get("/api/articles").json()["items"][0]
    assert item["published_at"] == "2026-12-15T02:00:00Z"


def test_category_filters(client):
    assert titles(client.get("/api/articles", params={"category": "economy"})) == ["코스피 상승 마감"]
    assert client.get("/api/articles", params={"category": "nope"}).status_code == 404


def test_search_matches_substring_in_title_and_summary(client):
    assert titles(client.get("/api/articles", params={"q": "대통령"})) == ["대통령이 국회 연설"]
    assert titles(client.get("/api/articles", params={"q": "반도체"})) == ["코스피 상승 마감"]
    body = client.get("/api/articles", params={"q": "대통령", "category": "economy"}).json()
    assert body["items"] == [] and body["total"] == 0


def test_search_terms_are_combined_with_and(client):
    assert titles(client.get("/api/articles", params={"q": "코스피 반도체"})) == ["코스피 상승 마감"]
    assert client.get("/api/articles", params={"q": "코스피 대통령"}).json()["total"] == 0
