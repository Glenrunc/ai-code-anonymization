# ai-code-anonymization

Scoping review (PICOC) on anonymizing customer data when using AI coding assistants

## Research

Scoping review, PICOC framework, PRISMA-ScR reporting. Search phase run with the
`sysrev-search` MCP tools (review_id `90b2230674a8`).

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

### Branch protection

`main` is not protected: this is a solo project, commits go straight to `main`, and the
local pre-commit hooks run the same checks as CI before each commit. Only the owner can
push, so the remaining risks are one's own mistakes:

- a `git push --force` that rewrites or loses history on GitHub;
- deleting `main` by accident;
- pushing a commit that skipped the hooks (`--no-verify`); CI then reports it, after the fact.

To block the first two without imposing pull requests, add a ruleset on `main` with
**Block force pushes** and **Restrict deletions** (Settings → Rules → Rulesets). If
collaborators join, also require a pull request and the `quality` and `security` checks.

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
