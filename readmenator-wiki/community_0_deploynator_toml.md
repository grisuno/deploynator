# deploynator: _toml

*Community 0 | 10 files | cohesion 0.37*

## Definition

This community groups 10 file(s) rooted at `deploynator` with dominant language py (cohesion 0.37). Central symbols: `DebRunner`, `DocsRunner`, `FormalRunner`, `PyPIRunner`, `TestBDDDeployScenarios`, `TestBDDPipeline`, `TestBuildCommand`, `TestCMakefileDetection`. Core file: `tests/test_toml.py` (30 symbols). Documented purpose: BDD-style tests for deploynator using behavior-driven patterns.  Feature: Multi-platform deployment As a developer I want to deploy my project to multiple git p.

## Files

| File | Language | Layer | Symbols | Doc |
|------|----------|-------|---------|-----|
| `deploynator/_deb.py` | py | utility | 9 | no |
| `deploynator/_docs.py` | py | utility | 3 | no |
| `deploynator/_pypi.py` | py | utility | 8 | no |
| `deploynator/_runner.py` | py | utility | 6 | no |
| `deploynator/_toml.py` | py | utility | 10 | no |
| `tests/bdd_test_deploy.py` | py | testing | 10 | yes |
| `tests/test_deb.py` | py | testing | 24 | yes |
| `tests/test_pypi.py` | py | testing | 25 | yes |
| `tests/test_runner.py` | py | testing | 22 | yes |
| `tests/test_toml.py` | py | testing | 30 | yes |

## Key Symbols

- `DebRunner` (class, `deploynator/_deb.py:12`) `class DebRunner` - Construye paquetes .deb desde fuentes C, espejo del flujo PyPI.
- `__init__` (method, `deploynator/_deb.py:35`) `def __init__(self, config)`
- `deb_make_target` (method, `deploynator/_deb.py:38`) `def deb_make_target(self, project_path)`
- `is_deb_project` (method, `deploynator/_deb.py:48`) `def is_deb_project(self, project_path)`
- `_outdir` (method, `deploynator/_deb.py:54`) `def _outdir(self, project_path, toml)`
- `clean` (method, `deploynator/_deb.py:62`) `def clean(self, project_path, toml)`
- `_collect_debs` (method, `deploynator/_deb.py:71`) `def _collect_debs(self, project_path, outdir)` - Busca *.deb en outdir, raíz del proyecto y dir padre.
- `build_command` (method, `deploynator/_deb.py:110`) `def build_command(self, project_path, toml)`
- `run` (method, `deploynator/_deb.py:126`) `def run(self, project_path, toml, version, verbose)`
- `DocsRunner` (class, `deploynator/_docs.py:10`) `class DocsRunner`
- `__init__` (method, `deploynator/_docs.py:11`) `def __init__(self, config)`
- `run` (method, `deploynator/_docs.py:14`) `def run(self, project_path, toml)`
- `PyPIRunner` (class, `deploynator/_pypi.py:12`) `class PyPIRunner`
- `__init__` (method, `deploynator/_pypi.py:13`) `def __init__(self, config)`
- `is_packaging_project` (method, `deploynator/_pypi.py:16`) `def is_packaging_project(self, project_path)`
- `has_credentials` (method, `deploynator/_pypi.py:33`) `def has_credentials(self)`
- `prompt_for_credentials` (method, `deploynator/_pypi.py:39`) `def prompt_for_credentials(self)` - Pide el token PyPI por input oculto solo si hay TTY.
- `save_pypirc` (method, `deploynator/_pypi.py:72`) `def save_pypirc(self, token, path)` - Guarda el token en ~/.pypirc (username __token__, modo 600).
- `clean` (method, `deploynator/_pypi.py:90`) `def clean(self, project_path, toml)`
- `run` (method, `deploynator/_pypi.py:107`) `def run(self, project_path, toml, version, token, verbose)`
- `TestRunner` (class, `deploynator/_runner.py:11`) `class TestRunner`
- `__init__` (method, `deploynator/_runner.py:12`) `def __init__(self, config)`
- `run` (method, `deploynator/_runner.py:15`) `def run(self, project_path, toml)`
- `FormalRunner` (class, `deploynator/_runner.py:57`) `class FormalRunner` - Runs the project's formal verification when [formal] enabled = true.
- `__init__` (method, `deploynator/_runner.py:65`) `def __init__(self, config)`
- `run` (method, `deploynator/_runner.py:68`) `def run(self, project_path, toml)`
- `_target_regex` (function, `deploynator/_toml.py:23`) `def _target_regex()`
- `list_make_targets` (function, `deploynator/_toml.py:31`) `def list_make_targets(project_path)` - Lee el Makefile y devuelve sus targets sin ejecutar nada.
- `_has_python_tests` (function, `deploynator/_toml.py:63`) `def _has_python_tests(project_path)`
- `looks_like_packaging_project` (function, `deploynator/_toml.py:75`) `def looks_like_packaging_project(project_path)` - Inferencia runtime (multi-proyecto): ¿es un paquete PyPI?

## Internal vs External Edges

- Internal resolved imports (EXTRACTED): 85
- Cross-boundary resolved imports (EXTRACTED): 88

## Connections

- [EXTRACTED] depends_on community 2 <-> 0 (strength 0.9): Extracted import edge crosses communities: deploynator/_app.py imports deploynator/_toml.py.
- [EXTRACTED] depends_on community 0 <-> 4 (strength 0.9): Extracted import edge crosses communities: deploynator/_deb.py imports deploynator/_config.py.
- [EXTRACTED] depends_on community 0 <-> 3 (strength 0.9): Extracted import edge crosses communities: tests/bdd_test_deploy.py imports deploynator/_models.py.
- [EXTRACTED] depends_on community 1 <-> 0 (strength 0.9): Extracted import edge crosses communities: tests/test_init.py imports deploynator/_toml.py.
- [INFERRED] bridges community 3 <-> 0 (strength 0.6): Inferred cross-community bridge: tests/test_models.py reaches tests/test_runner.py in 4 hops.

## Risks

- [taint high] `deploynator/_app.py` -> `deploynator/_toml.py` via `subprocess` (1 hops)
- [taint high] `deploynator/_app.py` -> `deploynator/_runner.py` via `subprocess` (2 hops)
- [taint high] `deploynator/_app.py` -> `deploynator/_docs.py` via `subprocess` (2 hops)
- [taint high] `deploynator/_app.py` -> `deploynator/_deb.py` via `subprocess` (2 hops)
- [taint high] `deploynator/_app.py` -> `deploynator/_pypi.py` via `subprocess` (2 hops)
- [taint high] `deploynator/_app.py` -> `deploynator/_toml.py` via `subprocess` (1 hops)

## Open Questions

- Why do 5 file(s) lack file-level docs (e.g. `deploynator/_deb.py`)? What purpose do they serve?
- What would break if the most connected file in deploynator: _toml changed?
- Should deploynator: _toml be split, given cohesion 0.37?

## Sources

- `deploynator/_deb.py`
- `deploynator/_docs.py`
- `deploynator/_pypi.py`
- `deploynator/_runner.py`
- `deploynator/_toml.py`
- `tests/bdd_test_deploy.py`
- `tests/test_deb.py`
- `tests/test_pypi.py`
- `tests/test_runner.py`
- `tests/test_toml.py`
