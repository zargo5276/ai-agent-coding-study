"""Categories, RSS feed sources and runtime settings."""

import os
from dataclasses import dataclass
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = BASE_DIR.parents[1]

# Supabase Postgres connection string (Project Settings > Database). Falls back to local SQLite for development.
DATABASE_URL = os.getenv("DATABASE_URL", f"sqlite:///{PROJECT_ROOT / 'data' / 'news.db'}")
# Origin of the React app, allowed by CORS when it is served from a different domain (e.g. Vercel).
FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")
COLLECT_INTERVAL_MINUTES = int(os.getenv("COLLECT_INTERVAL_MINUTES", "15"))
# Set to "0" to stop the web process from collecting on its own (e.g. in tests).
ENABLE_SCHEDULER = os.getenv("ENABLE_SCHEDULER", "1") == "1"
PAGE_SIZE = 20

# Category slug -> label shown in the UI. Order is the navigation order.
CATEGORIES: dict[str, str] = {
    "politics": "정치",
    "economy": "경제",
    "society": "사회",
    "culture": "문화",
}


@dataclass(frozen=True)
class Feed:
    source: str  # outlet name shown in the UI
    category: str  # a key of CATEGORIES
    url: str


# Korean outlets only. Each feed belongs to exactly one category.
FEEDS: list[Feed] = [
    Feed("연합뉴스", "politics", "https://www.yna.co.kr/rss/politics.xml"),
    Feed("연합뉴스", "economy", "https://www.yna.co.kr/rss/economy.xml"),
    Feed("연합뉴스", "society", "https://www.yna.co.kr/rss/society.xml"),
    Feed("연합뉴스", "culture", "https://www.yna.co.kr/rss/culture.xml"),
    Feed("한겨레", "politics", "https://www.hani.co.kr/rss/politics"),
    Feed("한겨레", "economy", "https://www.hani.co.kr/rss/economy"),
    Feed("한겨레", "society", "https://www.hani.co.kr/rss/society"),
    Feed("한겨레", "culture", "https://www.hani.co.kr/rss/culture"),
    Feed("동아일보", "politics", "https://rss.donga.com/politics.xml"),
    Feed("동아일보", "economy", "https://rss.donga.com/economy.xml"),
    Feed("동아일보", "society", "https://rss.donga.com/national.xml"),
    Feed("동아일보", "culture", "https://rss.donga.com/culture.xml"),
    Feed("SBS", "politics", "https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=01"),
    Feed("SBS", "economy", "https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=02"),
    Feed("SBS", "society", "https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=03"),
    Feed("SBS", "culture", "https://news.sbs.co.kr/news/SectionRssFeed.do?sectionId=07"),
]
