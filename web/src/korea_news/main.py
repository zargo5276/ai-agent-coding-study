"""FastAPI app: category pages, search, and the background collector."""

import logging
from contextlib import asynccontextmanager
from datetime import UTC, datetime, timedelta, timezone
from typing import Annotated

from apscheduler.schedulers.background import BackgroundScheduler
from fastapi import Depends, FastAPI, HTTPException, Query, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import false, func, or_, select
from sqlalchemy.orm import Session

from korea_news.collector import collect_all
from korea_news.config import BASE_DIR, CATEGORIES, COLLECT_INTERVAL_MINUTES, ENABLE_SCHEDULER, PAGE_SIZE
from korea_news.db import Article, get_session, init_db

logging.basicConfig(level=logging.INFO, format="%(levelname)s %(name)s: %(message)s")
KST = timezone(timedelta(hours=9))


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


app = FastAPI(title="한국 뉴스 모아보기", lifespan=lifespan)
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")
DbSession = Annotated[Session, Depends(get_session)]
Page = Annotated[int, Query(ge=1)]
templates = Jinja2Templates(directory=BASE_DIR / "templates")
# Times are stored as naive UTC; show them in Korean time.
templates.env.filters["kst"] = lambda dt: dt.replace(tzinfo=UTC).astimezone(KST).strftime("%m.%d %H:%M")
templates.env.globals["categories"] = CATEGORIES


def paginate(session: Session, stmt, page: int) -> tuple[list[Article], int]:
    total = session.scalar(select(func.count()).select_from(stmt.subquery())) or 0
    rows = session.scalars(
        stmt.order_by(Article.published_at.desc()).offset((page - 1) * PAGE_SIZE).limit(PAGE_SIZE)
    ).all()
    return list(rows), max(1, -(-total // PAGE_SIZE))


def render_list(request: Request, session: Session, stmt, page: int, **context) -> HTMLResponse:
    articles, pages = paginate(session, stmt, page)
    return templates.TemplateResponse(
        request, "list.html", {"articles": articles, "page": page, "pages": pages, **context}
    )


@app.get("/", response_class=HTMLResponse)
def index(request: Request, session: DbSession, page: Page = 1):
    return render_list(request, session, select(Article), page, heading="전체 최신 뉴스", active="")


@app.get("/category/{slug}", response_class=HTMLResponse)
def category(request: Request, slug: str, session: DbSession, page: Page = 1):
    if slug not in CATEGORIES:
        raise HTTPException(404, "없는 카테고리입니다")
    stmt = select(Article).where(Article.category == slug)
    return render_list(request, session, stmt, page, heading=f"{CATEGORIES[slug]} 뉴스", active=slug)


@app.get("/search", response_class=HTMLResponse)
def search(
    request: Request,
    session: DbSession,
    q: Annotated[str, Query(max_length=100)] = "",
    category: str = "",
    page: Page = 1,
):
    q = q.strip()
    stmt = select(Article)
    # Substring match on title and summary. Korean attaches particles to words
    # ("대통령이"), so substring matching finds more than whole-word matching.
    for term in q.split():
        pattern = f"%{term}%"
        stmt = stmt.where(or_(Article.title.like(pattern), Article.summary.like(pattern)))
    if category in CATEGORIES:
        stmt = stmt.where(Article.category == category)
    if not q:
        stmt = stmt.where(false())
    return render_list(
        request,
        session,
        stmt,
        page,
        heading=f"'{q}' 검색 결과" if q else "검색어를 입력하세요",
        active=category,
        q=q,
        search_category=category,
    )
