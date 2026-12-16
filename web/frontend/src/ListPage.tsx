import { useEffect, useState } from "react";
import { Link, useLocation, useParams, useSearchParams } from "react-router-dom";
import { fetchArticles, type ArticlePage } from "./api";
import { useCategories } from "./CategoriesContext";
import { formatKst } from "./format";

// One page component for "/", "/category/:slug" and "/search": they differ only in the query.
export default function ListPage() {
  const { slug = "" } = useParams();
  const location = useLocation();
  const [params] = useSearchParams();
  const categories = useCategories();

  const isSearch = location.pathname === "/search";
  const q = isSearch ? (params.get("q") ?? "").trim() : "";
  const category = isSearch ? (params.get("category") ?? "") : slug;
  const page = Math.max(1, Number(params.get("page")) || 1);
  const label = categories.find((c) => c.slug === category)?.label;

  const heading = isSearch
    ? q
      ? `'${q}' 검색 결과`
      : "검색어를 입력하세요"
    : label
      ? `${label} 뉴스`
      : "전체 최신 뉴스";

  // A search without terms is not sent to the API (the old server returned nothing for it).
  const shouldFetch = !isSearch || q !== "";
  const [data, setData] = useState<ArticlePage | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!shouldFetch) {
      setData(null);
      setError(null);
      return;
    }
    const controller = new AbortController();
    setLoading(true);
    setError(null);
    fetchArticles({ category, q, page }, controller.signal)
      .then(setData)
      .catch((e: unknown) => {
        if (controller.signal.aborted) return;
        setData(null);
        setError(e instanceof Error ? e.message : "알 수 없는 오류가 발생했습니다.");
      })
      .finally(() => {
        if (!controller.signal.aborted) setLoading(false);
      });
    return () => controller.abort();
  }, [shouldFetch, category, q, page]);

  let body: React.ReactNode;
  if (error) {
    body = <p className="empty">{error}</p>;
  } else if (loading && !data) {
    body = <p className="empty">불러오는 중…</p>;
  } else if (data && data.items.length > 0) {
    body = (
      <>
        <ul className="articles">
          {data.items.map((a) => (
            <li className="article" key={a.id}>
              <a className="title" href={a.url} target="_blank" rel="noopener noreferrer">
                {a.title}
              </a>
              {a.summary && <p className="summary">{a.summary}</p>}
              <div className="meta">
                <span className="badge">{categories.find((c) => c.slug === a.category)?.label ?? a.category}</span>
                <span>{a.source}</span>
                <time dateTime={a.published_at}>{formatKst(a.published_at)}</time>
              </div>
            </li>
          ))}
        </ul>
        {data.pages > 1 && <Pager page={data.page} pages={data.pages} />}
      </>
    );
  } else if (isSearch && q) {
    body = <p className="empty">검색 결과가 없습니다.</p>;
  } else if (!isSearch) {
    body = (
      <p className="empty">
        아직 수집된 기사가 없습니다. 잠시 후 새로고침하거나 <code>uv run collect</code>를 실행하세요.
      </p>
    );
  }

  return (
    <>
      <h1>{heading}</h1>
      {body}
    </>
  );
}

function Pager({ page, pages }: { page: number; pages: number }) {
  const location = useLocation();
  const [params] = useSearchParams();

  // Keep the current query (q, category) and change only the page number.
  const linkTo = (n: number) => {
    const qs = new URLSearchParams(params);
    qs.set("page", String(n));
    return `${location.pathname}?${qs}`;
  };

  return (
    <nav className="pager">
      {page > 1 ? <Link to={linkTo(page - 1)}>← 이전</Link> : <span />}
      <span>
        {page} / {pages}
      </span>
      {page < pages ? <Link to={linkTo(page + 1)}>다음 →</Link> : <span />}
    </nav>
  );
}
