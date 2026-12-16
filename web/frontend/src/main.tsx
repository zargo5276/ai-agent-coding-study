import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import { BrowserRouter, Route, Routes } from "react-router-dom";
import App from "./App";
import ListPage from "./ListPage";
import "./styles.css";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    <BrowserRouter>
      <Routes>
        <Route element={<App />}>
          <Route index element={<ListPage />} />
          <Route path="category/:slug" element={<ListPage />} />
          <Route path="search" element={<ListPage />} />
        </Route>
      </Routes>
    </BrowserRouter>
  </StrictMode>,
);
