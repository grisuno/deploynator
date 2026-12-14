# Configuration

`deploynator.toml` lives in the project root. CLI flags always win.

## `[project]`

| Key | Meaning |
| --- | --- |
| `name` | project name |
| `version_file` | file holding the version (`version.json`, `pyproject.toml`, `pkg/__init__.py`, ...) |
| `version_pattern` | optional regex for custom version formats |

## `[tests]`

| Key | Meaning |
| --- | --- |
| `commands` | list of commands, run with `shell=False` (shlex) in the project root |
| `timeout_s` | per-run timeout |
| `allow_no_tests` | if true and `commands = []`, the gate passes |

Without a `deploynator.toml`, C projects are auto-detected from the Makefile
(`test-host` > `test` > `check` > first `test-*`), and CMake/meson are detected
too.

## `[formal]`

Optional formal verification after tests: `enabled`, `command` (default
`canything formal .`), `timeout_s`. A failure blocks the release;
`--no-formal` skips it for one run.

## `[docs]`

`auto` (default true), `command` (default `python -m readmenator . --rebuild`),
`timeout_s`. Runs before the version write so the knowledge base reflects the
released state.

## `[deploy]`

`branch` (default `main`), `remote` (default `origin`), `message` (default
release message).

## `[pypi]`

`enabled`, `repo` (`pypi`, `testpypi` or a URL), `clean_dist`, `timeout_s`.
Credentials: `TWINE_PASSWORD`/`PYPI_TOKEN` (user `__token__`) or `~/.pypirc`.
Without credentials the upload is skipped with a warning; the rest of the
release continues.

## `[deb]`

For C projects: build a `.deb` and upload it as a release asset
(`build = ""` auto-detects `make deb` or `dpkg-buildpackage`).

## Project YAMLs

`projects/*.yaml` can describe multiple deployable projects:

```yaml
version: 1.0
name: my-app
path: "deploynator_repos/my-app"
platforms:
  github: { repo: "user/my-app", enabled: true }
  gitlab: { repo: "group/my-app", enabled: true }
version:
  file: version.json
  file_type: json
```
