# `deploynator._runner`

> Source: [deploynator/_runner.py:1](../../deploynator/_runner.py#L1) | language `py` | coverage 14.3% | [API index](../index.md)

## Contents

- **Classes:** [`TestRunner`](#testrunner), [`FormalRunner`](#formalrunner)
- **Constants:** [`DEFAULT_FORMAL_COMMAND`](#default_formal_command)

## Type Diagram

```mermaid
classDiagram
    direction LR
    class TestRunner
    TestRunner : __init__()
    TestRunner : run()
    class FormalRunner
    FormalRunner : __init__()
    FormalRunner : run()
```

## Classes

<a id="testrunner"></a>

### `TestRunner`

`class` | [deploynator/_runner.py:11](../../deploynator/_runner.py#L11)

```python
class TestRunner
```

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#testrunner-__init__) | constructor |  |
| [`run`](#testrunner-run) | method |  |

<a id="testrunner-__init__"></a>

#### `TestRunner.__init__`

`constructor` | [deploynator/_runner.py:12](../../deploynator/_runner.py#L12)

```python
def __init__(self, config: Config) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `Config` |  |  |

*Called by:* [`DeployOrchestrator.__init__`](deploynator._deploy.py.md#deployorchestrator-__init__)

<a id="testrunner-run"></a>

#### `TestRunner.run`

`method` | [deploynator/_runner.py:15](../../deploynator/_runner.py#L15)

```python
def run(self, project_path: str, toml: TomlConfig) -> tuple[bool, str]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_path` | `str` |  |  |
| `toml` | `TomlConfig` |  |  |

**Returns:** `tuple[bool, str]`

---

<a id="formalrunner"></a>

### `FormalRunner`

`class` | [deploynator/_runner.py:57](../../deploynator/_runner.py#L57)

```python
class FormalRunner
```

Runs the project's formal verification when [formal] enabled = true.

Off by default: formal proofs are opt-in per project. The command is
whatever the project's proof tool takes (`canything formal .`, a testme
script, a Lean build); its failure blocks the release, like a test.

**Members**

| Member | Kind | Summary |
|---|---|---|
| [`__init__`](#formalrunner-__init__) | constructor |  |
| [`run`](#formalrunner-run) | method |  |

<a id="formalrunner-__init__"></a>

#### `FormalRunner.__init__`

`constructor` | [deploynator/_runner.py:65](../../deploynator/_runner.py#L65)

```python
def __init__(self, config: Config) -> None
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `config` | `Config` |  |  |

*Called by:* [`DeployOrchestrator.__init__`](deploynator._deploy.py.md#deployorchestrator-__init__)

<a id="formalrunner-run"></a>

#### `FormalRunner.run`

`method` | [deploynator/_runner.py:68](../../deploynator/_runner.py#L68)

```python
def run(self, project_path: str, toml: TomlConfig) -> tuple[bool, str]
```

**Parameters**

| Name | Type | Default | Description |
|---|---|---|---|
| `project_path` | `str` |  |  |
| `toml` | `TomlConfig` |  |  |

**Returns:** `tuple[bool, str]`

---

## Constants

<a id="default_formal_command"></a>

### `DEFAULT_FORMAL_COMMAND`

`constant` | [deploynator/_runner.py:54](../../deploynator/_runner.py#L54)

```python
DEFAULT_FORMAL_COMMAND = 'canything formal .'
```

---
