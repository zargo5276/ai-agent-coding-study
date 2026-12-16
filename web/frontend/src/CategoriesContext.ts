import { createContext, useContext } from "react";
import type { Category } from "./api";

export const CategoriesContext = createContext<Category[]>([]);

export function useCategories(): Category[] {
  return useContext(CategoriesContext);
}
