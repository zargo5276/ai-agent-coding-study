import { useEffect, useState, type FormEvent } from "react";
import { Link, NavLink, Outlet, useNavigate, useSearchParams } from "react-router-dom";
import { fetchCategories, type Category } from "./api";
import { CategoriesContext, useCategories } from "./CategoriesContext";

// Page layout: header with search and category tabs, then the routed page.
export default function App() {
  const [categories, setCategories] = useState<Category[]>([]);

  useEffect(() => {
    const controller = new AbortController();
    fetchCategories(controller.signal)
      .then(setCategories)
      .catch(() => {
        /* the list pages show their own error messages */
      });
    return () => controller.abort();
  }, []);

  return (
    <CategoriesContext.Provider value={categories}>
      <header className="site-header">
        <div className="wrap">
          <Link className="logo" to="/">
            한국 뉴스 모아보기
          </Link>
          <SearchForm />
        </div>
        <nav className="wrap tabs">
          <NavLink to="/" end>
            전체
          </NavLink>
          {categories.map((c) => (
            <NavLink key={c.slug} to={`/category/${c.slug}`}>
              {c.label}
            </NavLink>
          ))}
        </nav>
      </header>
      <main className="wrap">
        <Outlet />
      </main>
      <footer className="wrap site-footer">
        기사의 저작권은 각 언론사에 있습니다. 제목을 누르면 원문으로 이동합니다.
      </footer>
    </CategoriesContext.Provider>
  );
}

function SearchForm() {
  const navigate = useNavigate();
  const [params] = useSearchParams();
  const categories = useCategories();
  const [q, setQ] = useState(params.get("q") ?? "");
  const [category, setCategory] = useState(params.get("category") ?? "");

  function onSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    const term = q.trim();
    if (!term) return;
    const qs = new URLSearchParams({ q: term });
    if (category) qs.set("category", category);
    navigate(`/search?${qs}`);
  }

  return (
    <form className="search" role="search" onSubmit={onSubmit}>
      <input
        type="search"
        value={q}
        onChange={(e) => setQ(e.target.value)}
        placeholder="기사 검색"
        aria-label="검색어"
        maxLength={100}
      />
      <select value={category} onChange={(e) => setCategory(e.target.value)} aria-label="카테고리">
        <option value="">전체</option>
        {categories.map((c) => (
          <option key={c.slug} value={c.slug}>
            {c.label}
          </option>
        ))}
      </select>
      <button type="submit">검색</button>
    </form>
  );
}
