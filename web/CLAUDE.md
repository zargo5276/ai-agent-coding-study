# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

A Python website that collects recent **Korean** news from outlet RSS feeds and shows the latest articles by category (정치/경제/사회/문화), with search. Requirements are in `prd.md` (Korean). Reply to the user in Korean; UI text is Korean.

Stack: React + Vite + TypeScript frontend (`frontend/`), FastAPI JSON API (`src/korea_news/`), SQLAlchemy 2 on Supabase Postgres (SQLite for local dev and tests), feedparser + httpx for collection, APScheduler for periodic collection. Backend managed with `uv`, Python 3.13 (`.python-version`); frontend with npm. Deployment: frontend on Vercel, API hosted separately (see Deployment).

## Commands

```sh
uv sync                                   # install deps (incl. dev group)
uv run korea-news                         # dev server with reload, http://127.0.0.1:8000
uv run collect                            # fetch all feeds once (CLI)
uv run pytest                             # all tests (backend)
cd frontend && npm install && npm run dev # React dev server, http://localhost:5173 (proxies /api to :8000)
cd frontend && npm run build              # type-check + production build to frontend/dist
uv run pytest tests/test_routes.py::test_category_filters   # one test
uv run ruff check --fix . && uv run ruff format .           # lint + format
```

Environment variables (see `src/korea_news/config.py`): `DATABASE_URL` (Supabase Postgres connection string, default `sqlite:///data/news.db`; a plain `postgresql://` URL works), `FRONTEND_ORIGIN` (CORS origin, default `http://localhost:5173`), `COLLECT_INTERVAL_MINUTES` (default 15), `ENABLE_SCHEDULER` (`0` turns off in-process collection). Frontend: `VITE_API_BASE` (empty in dev; set to the API's public URL when it is hosted on another domain).

## Architecture

Code lives in `src/korea_news/`.

- `config.py` is the single source of truth for `CATEGORIES` (slug → Korean label, also the nav order) and `FEEDS`. Every feed maps to exactly one category, so categories come from which feed an article was found in, not from its content. To add an outlet or category, edit only this file; a new category needs a feed for it.
- `collector.py`: fetch, then `parse_feed` (strip HTML, cap the summary at 300 chars, convert the date to naive UTC), then `save_new` (dedup by `url`). A failing feed is logged and skipped. It deliberately stores only title, summary and link, never the full article text (copyright), and the UI links out to the outlet.
- `db.py`: the single `Article` model. Datetimes are stored as **naive UTC**; templates convert them to KST with the `kst` Jinja filter defined in `main.py`.
- `main.py`: JSON API under `/api`. `GET /api/categories` and `GET /api/articles?category=&q=&page=` (returns `{items, total, page, pages}`, 404 for an unknown category). `paginate` builds the page. The React pages `/`, `/category/:slug` and `/search` (in `frontend/src/ListPage.tsx`) call these endpoints; the server renders no HTML. The app lifespan creates tables and starts a `BackgroundScheduler` that runs `collect_all` right away and then every interval. Running several web workers would therefore collect several times; for that setup, set `ENABLE_SCHEDULER=0` and run `uv run collect` from cron instead.
- Search is an `ILIKE '%term%'` AND across whitespace-separated terms, over title and summary (case-insensitive on Postgres too). This is substring matching on purpose: Korean attaches particles to words (대통령이), so whole-word full-text search misses matches. If the data outgrows ILIKE, the planned path is a `pg_trgm` index on Supabase Postgres, or OpenSearch with the `nori` analyzer.
- `frontend/`: `src/api.ts` (typed fetch helpers), `src/ListPage.tsx` (one page for all three list routes), `src/App.tsx` (header, search, tabs), `src/format.ts` (UTC to KST). Categories come from the API, not hard-coded in the frontend.

## Deployment

- Frontend: Vercel, project root `web/frontend` (`vercel.json` holds the build settings and the SPA rewrite). Build-time variable: `VITE_API_BASE`.
- API: any host that runs `uvicorn korea_news.main:app`. Set `DATABASE_URL` to the Supabase connection string, `FRONTEND_ORIGIN` to the Vercel URL, and `ENABLE_SCHEDULER=0` if the host runs several instances (then run `uv run collect` on a schedule).

## Gotchas

- 한겨레 feeds have no publish date, so `entry_published_at` falls back to the first time the article was collected.
- The same article URL can appear in several feeds or categories; the first one stored wins.
- Tests use in-memory SQLite, so they do not exercise Postgres-specific behavior. `tests/conftest.py` sets `DATABASE_URL`/`ENABLE_SCHEDULER` before importing the app and patches `SessionLocal` in both `db` and `collector`. Tests never hit the network.
- Supabase: `DATABASE_URL` holds the database password. Never commit it or put it in the frontend; the browser only talks to the API.
- On Windows, the console code page (cp949) can break printing of Korean or special characters; set `PYTHONIOENCODING=utf-8` when a script prints feed text.
