"""Kernel-checked laws for the pure logic inside deploynator.

Every law here mirrors a pure decision function that deploynator already
tests with pytest (semver bump, max version, timeout clamp, platform auth
env). The original tests are kept untouched: this file is the formal
counterpart, verified by testme/Lean when `pytest --testme` runs with a
Lean toolchain available.

Scope note: deploynator's real functions live in classes and dataclasses
(VersionInfo.bump, SemverManager.max_version, ...). testme models a pure
function subset without classes, IO or fixtures, so the laws restate the
same decision logic as free functions over the modeled types.
"""

import pytest

testme = pytest.importorskip("testme")
law = testme.law


def bump(major, minor, patch, strategy):
    if strategy == "major":
        return [major + 1, 0, 0]
    if strategy == "minor":
        return [major, minor + 1, 0]
    if strategy == "patch":
        return [major, minor, patch + 1]
    return [major, minor, patch]


def max_version(amaj, amin, apat, bmaj, bmin, bpat):
    if amaj > bmaj:
        return [amaj, amin, apat]
    if amaj < bmaj:
        return [bmaj, bmin, bpat]
    if amin > bmin:
        return [amaj, amin, apat]
    if amin < bmin:
        return [bmaj, bmin, bpat]
    if apat >= bpat:
        return [amaj, amin, apat]
    return [bmaj, bmin, bpat]


def clamp_timeout(value):
    if value < 1:
        return 1
    if value > 3600:
        return 3600
    return value


def auth_env(name):
    if name == "GITHUB":
        return "GITHUB_TOKEN"
    if name == "GITLAB":
        return "GITLAB_TOKEN"
    return "BITBUCKET_TOKEN"


@law(requires="True", ensures="bump(1, 2, 3, 'major') == [2, 0, 0]", proof="rfl")
def test_bump_major():
    assert bump(1, 2, 3, "major") == [2, 0, 0]


@law(requires="True", ensures="bump(1, 2, 3, 'minor') == [1, 3, 0]", proof="rfl")
def test_bump_minor():
    assert bump(1, 2, 3, "minor") == [1, 3, 0]


@law(requires="True", ensures="bump(1, 2, 3, 'patch') == [1, 2, 4]", proof="rfl")
def test_bump_patch():
    assert bump(1, 2, 3, "patch") == [1, 2, 4]


@law(requires="True", ensures="bump(1, 2, 3, None) == [1, 2, 3]", proof="rfl")
def test_bump_none():
    assert bump(1, 2, 3, None) == [1, 2, 3]


@law(requires="True", ensures="clamp_timeout(0) == 1", proof="rfl")
def test_clamp_low():
    assert clamp_timeout(0) == 1


@law(requires="True", ensures="clamp_timeout(9999) == 3600", proof="rfl")
def test_clamp_high():
    assert clamp_timeout(9999) == 3600


@law(requires="True", ensures="clamp_timeout(42) == 42", proof="rfl")
def test_clamp_mid():
    assert clamp_timeout(42) == 42


@law(requires="True", ensures="max_version(2, 0, 0, 1, 9, 9) == [2, 0, 0]", proof="rfl")
def test_max_major():
    assert max_version(2, 0, 0, 1, 9, 9) == [2, 0, 0]


@law(requires="True", ensures="max_version(1, 9, 9, 2, 0, 0) == [2, 0, 0]", proof="rfl")
def test_max_major_b():
    assert max_version(1, 9, 9, 2, 0, 0) == [2, 0, 0]


@law(requires="True", ensures="max_version(1, 2, 3, 1, 4, 0) == [1, 4, 0]", proof="rfl")
def test_max_minor():
    assert max_version(1, 2, 3, 1, 4, 0) == [1, 4, 0]


@law(requires="True", ensures="max_version(1, 2, 5, 1, 2, 3) == [1, 2, 5]", proof="rfl")
def test_max_patch():
    assert max_version(1, 2, 5, 1, 2, 3) == [1, 2, 5]


@law(requires="True", ensures="auth_env('GITHUB') == 'GITHUB_TOKEN'", proof="rfl")
def test_auth_github():
    assert auth_env("GITHUB") == "GITHUB_TOKEN"


@law(requires="True", ensures="auth_env('OTHER') == 'BITBUCKET_TOKEN'", proof="rfl")
def test_auth_other():
    assert auth_env("OTHER") == "BITBUCKET_TOKEN"
