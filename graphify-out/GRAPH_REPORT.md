# Graph Report - RAG-PDF-Assistant  (2026-11-27)

## Corpus Check
- 9 files · ~1,099 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 3 file(s) not represented in the graph (top: (none) 3)

## Summary
- 33 nodes · 29 edges · 8 communities (3 shown, 5 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `dafba108`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- process_and_upload
- RAG Document Assistant
- RAG Document Assistant — Agent Rules

## God Nodes (most connected - your core abstractions)
1. `process_and_upload()` - 4 edges
2. `RAG Document Assistant — Agent Rules` - 4 edges
3. `RAG Document Assistant` - 4 edges
4. `embed_text()` - 3 edges
5. `main()` - 3 edges
6. `Architecture Overview` - 3 edges
7. `Directory & File Guide` - 2 edges
8. `Generates a 768-dimensional vector for a given string using Gemini.` - 1 edges
9. `Parses a PDF, chunks it using HybridChunker, embeds it, and uploads to Supabase.` - 1 edges
10. `Codebase Navigation (Graphify First)` - 1 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (8 total, 5 thin omitted)

### Community 1 - "process_and_upload"
Cohesion: 0.33
Nodes (3): embed_text(), main(), process_and_upload()

### Community 2 - "RAG Document Assistant"
Cohesion: 0.25
Nodes (7): 1. Offline Ingestion Pipeline (Admin / Python), 2. Live Web Application (User Facing / Next.js), Architecture Overview, Directory & File Guide, Project Structure, RAG Document Assistant, Root

### Community 7 - "RAG Document Assistant — Agent Rules"
Cohesion: 0.40
Nodes (4): Codebase Navigation (Graphify First), Project Layout, RAG Document Assistant — Agent Rules, Safety Rules

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `process_and_upload()` connect `process_and_upload` to `ingest.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Why does `embed_text()` connect `process_and_upload` to `ingest.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._