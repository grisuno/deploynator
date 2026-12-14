# Release flow

`deploynator release` is one transaction with a fixed order:

1. **Tests** (`[tests].commands`) -- a failure aborts before anything changes.
2. **Formal** (`[formal]`, optional) -- a failure aborts.
3. **Docs** (`[docs]`, optional) -- ReadMenator regenerates the knowledge base;
   a failure is reported but does not abort.
4. **Version write** -- the next version is computed from the version file/tag
   and the commit type, tag collisions are resolved (see below), and the
   version is written to `version_file`.
5. **Commit** -- conventional commit with changelog and file list.
6. **Tag** -- `Version X.Y.Z`.
7. **Push** -- branch and tags to the remote.
8. **Release** -- per platform (GitHub/GitLab/Bitbucket), with notes and
   assets (`.deb` when enabled).
9. **PyPI** -- clean `dist/`, build, `twine upload`.

## Semver

| Commit type | Bump |
| --- | --- |
| feat | minor |
| fix, hotfix, docs, refactor, style, chore, test, patch | patch |
| release | none |

`--bump major|minor|patch` forces the bump.

## Tag collisions

The next version is the first one that is neither in the version file nor an
existing tag:

```
current = max(version_file, latest_tag)
next    = bump(current, type)
while tag(next) exists: next = next + patch
```

The collision is resolved **before** the version file is written, so the
committed version, the tag and the PyPI upload always carry the same number.
This is regression-tested in `tests/test_path_deploy.py::TestTagCollision`.

## Failure semantics

- Test or formal failure: nothing is committed or pushed.
- Docs failure: deploy continues (docs are regenerated later).
- Push/release/upload failure: the command reports which platform failed and
  exits non-zero; commits and tags already pushed are not rolled back.
