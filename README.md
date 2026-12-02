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

### First push to GitHub: protect `main`

CI only reports failures; branch protection is what blocks broken code from `main`.
On GitHub: **Settings → Branches → Add branch ruleset** (or "Add rule") for `main`:

- Require a pull request before merging
- Require status checks to pass: `quality`, `security`
- Block force pushes

Or with the GitHub CLI (after the first CI run, so the checks exist):

```bash
gh api -X PUT repos/{owner}/{repo}/branches/main/protection \
  -F required_status_checks[strict]=true \
  -f "required_status_checks[contexts][]=quality" \
  -f "required_status_checks[contexts][]=security" \
  -F enforce_admins=false -F required_pull_request_reviews=null \
  -F restrictions=null -F allow_force_pushes=false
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
