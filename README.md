# ai-code-anonymization

Scoping review (PICOC) on anonymizing customer data when using AI coding assistants

## Research

Scoping review, PICOC framework, PRISMA-ScR reporting. Search phase run with the
`litpilot` MCP tools (named sysrev-search until 2026-12-03) (review_id `be854f75ddbd`).

| Folder | Content |
|---|---|
| `protocol/` | Review protocol: question, PICOC, eligibility, sources |
| `search/` | Strategy, per-database strings, known studies, grey literature log |
| `search/exports/` | Database exports (git-ignored: licensed data) |
| `screening/` | Deduplicated records and screening exports (git-ignored) |
| `extraction/` | Data-charting form |
| `src/` | Analysis code, when needed |

Workflow: `search_sources` (arXiv, OpenAlex, Semantic Scholar) → run `search/strings/` in
licensed databases → `import_export` → `deduplicate` → `export_records` to `screening/` →
screening → `chase_citations` → `prisma_report`.

## Setup

```bash
uv sync
uv run pre-commit install
```

## Development

```bash
uv run pytest            # tests
uv run ruff check .      # lint
uv run ruff format .     # format
uv run pyright           # type check
uv run lint-imports      # architecture contracts
```

## Release

```bash
uv version --bump minor              # or patch / major
git commit -am "chore: release v$(uv version --short)"
git tag "v$(uv version --short)" && git push && git push --tags
```
