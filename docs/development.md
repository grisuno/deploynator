# Development

## Tests

```bash
python -m pytest tests/ -q
```

231+ tests cover the contracts: config, models, git, changelog, semver,
deploy orchestration, PyPI, deb, TOML, receipts, MCP/CLI and end-to-end
releases against temporary bare repos.

## Layout

| Path | Role |
| --- | --- |
| `deploynator/` | the package (see `docs/architecture` in README for the contracts) |
| `tests/` | pytest suite |
| `projects/` | YAML project definitions used for self-deployment |
| `specs/` | design notes |
| `readmenator-*`, `KNOWLEDGE_BASE.md` | generated knowledge base |

## Self-deployment

`deploynator.toml` in the repo root configures deploynator releasing itself:
tests gate, ReadMenator docs, PyPI upload to `deploynator`.

```bash
deploynator release --type feat --project . --dry-run
deploynator release --type feat --project .
```

## MCP

`deploynator serve <path>` exposes the release flow over MCP stdio for agent
harnesses; the CLI is the fallback with the same logic.

## Conventions

- Conventional commits; the commit type drives the semver bump.
- Never release with `--no-test` outside a local experiment.
- A release is atomic in intent: if the gate fails, nothing is pushed.
