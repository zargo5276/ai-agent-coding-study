# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project

A Python website that collects recent **Korean** news from outlet RSS feeds and shows the latest articles by category (정치/경제/사회/문화), with search. Requirements are in `prd.md` (Korean). Reply to the user in Korean; UI text is Korean.

Stack: FastAPI + Jinja2 (server-rendered HTML), SQLAlchemy 2 + SQLite, feedparser + httpx for collection, APScheduler for periodic collection. Managed with `uv`, Python 3.13 (`.python-version`).

## Commands

```sh
uv sync                                   # install deps (incl. dev group)
uv run korea-news                         # dev server with reload, http://127.0.0.1:8000
uv run collect                            # fetch all feeds once (CLI)
uv run pytest                             # all tests
uv run pytest tests/test_routes.py::test_category_filters   # one test
uv run ruff check --fix . && uv run ruff format .           # lint + format
```

Environment variables (see `src/korea_news/config.py`): `DATABASE_URL` (default `sqlite:///data/news.db`), `COLLECT_INTERVAL_MINUTES` (default 15), `ENABLE_SCHEDULER` (`0` turns off in-process collection).

## Architecture

Code lives in `src/korea_news/`.

- `config.py` is the single source of truth for `CATEGORIES` (slug → Korean label, also the nav order) and `FEEDS`. Every feed maps to exactly one category, so categories come from which feed an article was found in, not from its content. To add an outlet or category, edit only this file; a new category needs a feed for it.
- `collector.py`: fetch, then `parse_feed` (strip HTML, cap the summary at 300 chars, convert the date to naive UTC), then `save_new` (dedup by `url`). A failing feed is logged and skipped. It deliberately stores only title, summary and link, never the full article text (copyright), and the UI links out to the outlet.
- `db.py`: the single `Article` model. Datetimes are stored as **naive UTC**; templates convert them to KST with the `kst` Jinja filter defined in `main.py`.
- `main.py`: routes `/`, `/category/{slug}` and `/search?q=&category=&page=` all render `templates/list.html` through `render_list`/`paginate`. The app lifespan creates tables and starts a `BackgroundScheduler` that runs `collect_all` right away and then every interval. Running several web workers would therefore collect several times; for that setup, set `ENABLE_SCHEDULER=0` and run `uv run collect` from cron instead.
- Search is a `LIKE '%term%'` AND across whitespace-separated terms, over title and summary. This is substring matching on purpose: Korean attaches particles to words (대통령이), so whole-word full-text search misses matches. If the data outgrows LIKE, the planned path is PostgreSQL + `pg_trgm`, or OpenSearch with the `nori` analyzer.

## Gotchas

- 한겨레 feeds have no publish date, so `entry_published_at` falls back to the first time the article was collected.
- The same article URL can appear in several feeds or categories; the first one stored wins.
- Tests use in-memory SQLite. `tests/conftest.py` sets `DATABASE_URL`/`ENABLE_SCHEDULER` before importing the app and patches `SessionLocal` in both `db` and `collector`. Tests never hit the network.
- On Windows, the console code page (cp949) can break printing of Korean or special characters; set `PYTHONIOENCODING=utf-8` when a script prints feed text.
