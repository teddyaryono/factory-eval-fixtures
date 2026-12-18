"""Web links for a git remote (GitHub and GitLab forms)."""

import re

_SSH = re.compile(r"^(?:ssh://)?git@([^:/]+)[:/](.+)$")


def web_url(remote: str) -> str:
    """https://host/path for an https or ssh remote."""
    remote = remote.strip()
    m = _SSH.match(remote)
    if m:
        host, path = m.groups()
    else:
        if not remote.startswith(("https://", "http://")):
            raise ValueError(f"not a git remote: {remote!r}")
        host, _, path = remote.split("://", 1)[1].partition("/")
    if path.endswith(".git"):
        path = path[:-4]
    path = path.rstrip("/")
    if not host or not path:
        raise ValueError(f"not a git remote: {remote!r}")
    return f"https://{host}/{path}"


def commit_url(remote: str, sha: str) -> str:
    return f"{web_url(remote)}/commit/{sha}"


def file_url(remote: str, sha: str, path: str) -> str:
    return f"{web_url(remote)}/blob/{sha}/{path.lstrip('/')}"
