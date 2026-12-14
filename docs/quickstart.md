# Quickstart

## Install

```bash
pip install deploynator           # from PyPI
# or from source
git clone https://github.com/grisuno/deploynator.git
cd deploynator && pip install .
```

Optional platform CLIs: `gh` (GitHub), `glab` (GitLab), `bb` (Bitbucket).
Optional: `readmenator` for the docs step, `twine` and `build` for PyPI.

## First release

```bash
cd my-project
deploynator init                 # writes deploynator.toml
deploynator auth status          # check platform CLIs
deploynator release --type feat --project . --dry-run   # preview
deploynator release --type feat --project .
```

`--dry-run` prints the version and the planned steps without touching
anything. The real run executes, in order: tests, formal (optional), docs
(optional), commit, tag, push, GitHub/GitLab/Bitbucket release, PyPI upload.

## As a library

```python
from deploynator import DeploynatorApp
from deploynator._config import Config

app = DeploynatorApp(Config.create())
app.status()
app.release(commit_type="feat", subject="add login", dry_run=True)
```

## Interactive mode

`deploynator` with no flags opens the menu; `deploynator interactive` is the
explicit form. Headless automation always uses flags.

## Next

- [commands.md](commands.md) -- every command.
- [configuration.md](configuration.md) -- `deploynator.toml`.
- [release-flow.md](release-flow.md) -- what a release does, step by step.
