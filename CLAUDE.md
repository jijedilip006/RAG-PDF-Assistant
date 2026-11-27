# RAG Document Assistant — Agent Rules

## Codebase Navigation (Graphify First)
- Always read `graphify-out/GRAPH_REPORT.md` first to understand the architecture before searching or reading individual files.
- Before running broad `grep` or file-discovery searches across the repo, query `graphify-out/graph.json` (or use the `/graphify` skill) to locate the relevant modules and dependencies.
- Only read full source files once you know the exact files needed for the task.

## Project Layout
- `ingestion/`: Offline Python ingestion pipeline (`ingest.py`) for chunking/embedding documents.
- `web/`: Next.js App Router frontend and API routes (`src/app/api/chat/route.ts`).

## Safety Rules
- Never read, print, or commit `.env`, `ingestion/.env`, or `web/.env.local`.
- Do not modify files inside `ingestion/data/`.