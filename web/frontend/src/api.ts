// Types and fetch helpers for the FastAPI JSON API (see web/src/korea_news/main.py).

export interface Category {
  slug: string;
  label: string;
}

export interface Article {
  id: number;
  url: string;
  title: string;
  summary: string;
  source: string;
  category: string;
  published_at: string; // ISO 8601 in UTC, e.g. "2026-12-15T02:00:00Z"
}

export interface ArticlePage {
  items: Article[];
  total: number;
  page: number;
  pages: number;
}

// Empty in development (Vite proxies /api). Set VITE_API_BASE at build time when the API is hosted elsewhere.
const API_BASE = import.meta.env.VITE_API_BASE ?? "";

export class ApiError extends Error {
  constructor(
    message: string,
    readonly status: number,
  ) {
    super(message);
  }
}

async function getJson<T>(path: string, signal?: AbortSignal): Promise<T> {
  const res = await fetch(`${API_BASE}${path}`, { signal });
  if (!res.ok) {
    const body = await res.json().catch(() => null);
    throw new ApiError(body?.detail ?? `요청에 실패했습니다 (${res.status})`, res.status);
  }
  return res.json() as Promise<T>;
}

export function fetchCategories(signal?: AbortSignal): Promise<Category[]> {
  return getJson<Category[]>("/api/categories", signal);
}

export function fetchArticles(
  params: { category?: string; q?: string; page: number },
  signal?: AbortSignal,
): Promise<ArticlePage> {
  const qs = new URLSearchParams({ page: String(params.page) });
  if (params.category) qs.set("category", params.category);
  if (params.q) qs.set("q", params.q);
  return getJson<ArticlePage>(`/api/articles?${qs}`, signal);
}
