"""Korean news aggregator."""


def main() -> None:
    """`uv run korea-news`: start the dev server."""
    import uvicorn

    uvicorn.run("korea_news.main:app", reload=True)
