# Commands

| Command | Purpose |
| --- | --- |
| `deploynator` / `deploynator interactive` | guided menu |
| `deploynator init` | create `deploynator.toml` in the current directory |
| `deploynator auth login --platforms github gitlab` | authenticate platform CLIs |
| `deploynator auth status` | show authentication state |
| `deploynator start --type feat --desc add-login [--remote]` | create a feature branch |
| `deploynator commit --type feat --subject "..." [--scope s] [--body b] [--dry-run]` | conventional commit |
| `deploynator release --type TYPE --project NAME [flags]` | full release |
| `deploynator docs` | regenerate documentation with ReadMenator |
| `deploynator workflow --all` | generate CI workflow files |
| `deploynator status` | repository status |
| `deploynator serve <path>` | MCP server over stdio |

## Release flags

| Flag | Effect |
| --- | --- |
| `--project NAME` / `--all` | which project(s) to release |
| `--type TYPE` | feat, fix, hotfix, docs, refactor, style, chore, test, release, patch |
| `--bump major\|minor\|patch` | force the semver bump |
| `--dry-run` | print the plan, change nothing |
| `--no-test` | skip the test gate (never in CI) |
| `--no-docs` | skip the ReadMenator docs step |
| `--no-pypi`, `--no-deb`, `--no-formal` | skip those steps |
| `--platforms github gitlab` | restrict platforms |
| `--bump`, `--subject`, `--message` | override the release message |

Headless mode means "with flags"; the bare command is always interactive.
