"""FastAPI app: JSON API for categories, articles and search, plus the background collector.

The React frontend (web/frontend) calls these endpoints; this module no longer renders HTML.
"""

import logging
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from typing import Annotated

from apscheduler.schedulers.background import BackgroundScheduler
from fastapi import APIRouter, Depends, FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, ConfigDict, field_validator
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from korea_news.collector import collect_all
from korea_news.config import CATEGORIES, COLLECT_INTERVAL_MINUTES, ENABLE_SCHEDULER, FRONTEND_ORIGIN, PAGE_SIZE
from korea_news.db import Article, get_session, init_db

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")


@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    scheduler = None
    if ENABLE_SCHEDULER:
        scheduler = BackgroundScheduler()
        # next_run_time=now: collect once right after startup, then every interval.
        scheduler.add_job(
            collect_all, "interval", minutes=COLLECT_INTERVAL_MINUTES, next_run_time=datetime.now(), max_instances=1
        )
        scheduler.start()
    yield
    if scheduler:
        scheduler.shutdown(wait=False)


app = FastAPI(title="한국 뉴스 모아보기 API", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=[FRONTEND_ORIGIN],
    allow_methods=["GET"],
    allow_headers=["*"],
)

api = APIRouter(prefix="/api")
DbSession = Annotated[Session, Depends(get_session)]
Page = Annotated[int, Query(ge=1)]


class CategoryOut(BaseModel):
    slug: str
    label: str


class ArticleOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    url: str
    title: str
    summary: str
    source: str
    category: str
    published_at: datetime

    @field_validator("published_at")
    @classmethod
    def as_utc(cls, value: datetime) -> datetime:
        # Stored as naive UTC; mark it so the JSON carries a "Z" and the browser converts it to local time.
        return value.replace(tzinfo=UTC)


class ArticlePage(BaseModel):
    items: list[ArticleOut]
    total: int
    page: int
    pages: int


def paginate(session: Session, stmt, page: int) -> ArticlePage:
    total = session.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    rows = session.scalars(
        stmt.order_by(Article.published_at.desc()).offset((page - 1) * PAGE_SIZE).limit(PAGE_SIZE)
    ).all()
    return ArticlePage(
        items=[ArticleOut.model_validate(r) for r in rows],
        total=total,
        page=page,
        pages=max(1, -(-total // PAGE_SIZE)),
    )


@api.get("/categories", response_model=list[CategoryOut])
def list_categories():
    """Category slugs and Korean labels, in navigation order."""
    return [CategoryOut(slug=slug, label=label) for slug, label in CATEGORIES.items()]


@api.get("/articles", response_model=ArticlePage)
def list_articles(
    session: DbSession,
    category: str = "",
    q: Annotated[str, Query(max_length=100)] = "",
    page: Page = 1,
):
    """Latest articles, optionally filtered by category and by search terms (AND across terms).

    Search is a case-insensitive substring match on title and summary. Korean attaches particles
    to words ("대통령이"), so substring matching finds more than whole-word matching.
    """
    if category and category not in CATEGORIES:
        raise HTTPException(404, "없는 카테고리입니다")
    stmt = select(Article)
    for term in q.split():
        pattern = f"%{term}%"
        stmt = stmt.where((Article.title.ilike(pattern)) | (Article.summary.ilike(pattern)))
    if category:
        stmt = stmt.where(Article.category == category)
    return paginate(session, stmt, page)


app.include_router(api)
