# Graph Report - RAG-PDF-Assistant  (2026-11-27)

## Corpus Check
- Corpus is ~1,099 words - fits in a single context window. You may not need a graph.

## Summary
- 20 nodes · 18 edges · 7 communities (0 shown, 7 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Community 1
- Community 2

## God Nodes (most connected - your core abstractions)
1. `process_and_upload()` - 4 edges
2. `embed_text()` - 3 edges
3. `main()` - 3 edges
4. `Generates a 768-dimensional vector for a given string using Gemini.` - 1 edges
5. `Parses a PDF, chunks it using HybridChunker, embeds it, and uploads to Supabase.` - 1 edges

## Surprising Connections (you probably didn't know these)
- `main()` --calls--> `process_and_upload()`  [EXTRACTED]
  ingestion/ingest.py → ingestion/ingest.py  _Bridges community 1 → community 2_

## Import Cycles
- None detected.

## Communities (7 total, 7 thin omitted)

## Knowledge Gaps
- **7 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `process_and_upload()` connect `Community 1` to `Community 0`, `Community 2`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Why does `embed_text()` connect `Community 1` to `Community 0`?**
  _High betweenness centrality (0.082) - this node is a cross-community bridge._
- **Why does `main()` connect `Community 2` to `Community 0`, `Community 1`?**
  _High betweenness centrality (0.006) - this node is a cross-community bridge._