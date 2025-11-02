# Frontend Separation Guide

Goal: separate React frontend from Spring Boot backend and configure CORS and stable API base URLs.

Checklist:
- Identify bundling (static/) and build chain
- Catalog API calls in the frontend; replace relative paths
- Configure CORS in backend and environment‑based API base URL in frontend
- Deploy SPA via CDN or static hosting; keep API under api.example.com

Risks: server‑injected variables, mixed Thymeleaf/React pages, session‑based auth.

