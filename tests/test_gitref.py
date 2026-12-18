import pytest
from gitref.branches import check_branch
from gitref.urls import commit_url, file_url, web_url


def test_web_url_forms():
    assert web_url("https://github.com/org/repo.git") == "https://github.com/org/repo"
    assert web_url("git@github.com:org/repo.git") == "https://github.com/org/repo"
    assert web_url("https://gitlab.com/group/sub/repo") == "https://gitlab.com/group/sub/repo"


def test_links():
    assert commit_url("git@github.com:org/repo.git", "abc") == "https://github.com/org/repo/commit/abc"
    assert file_url("https://github.com/org/repo", "abc", "/src/a.py") == "https://github.com/org/repo/blob/abc/src/a.py"


def test_branches():
    assert check_branch("feature/login") == "feature/login"
    with pytest.raises(ValueError):
        check_branch("factory/run-1")
    with pytest.raises(ValueError):
        check_branch("has space")
