from __future__ import annotations

import json
import os
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import dataclass
from typing import Any


class GitHubError(RuntimeError):
    """Raised when GitHub returns an API error."""


@dataclass(frozen=True)
class GitHubClient:
    token: str | None = None
    api_base: str = "https://api.github.com"

    @classmethod
    def from_env(cls) -> "GitHubClient":
        return cls(token=os.environ.get("GITHUB_TOKEN"))

    def get(self, path: str, params: dict[str, Any] | None = None) -> Any:
        if not path.startswith("/"):
            path = "/" + path
        url = self.api_base + path
        if params:
            url += "?" + urllib.parse.urlencode(params)

        headers = {
            "Accept": "application/vnd.github+json",
            "User-Agent": "oss-maintainer-kit/0.1",
        }
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"

        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=20) as response:
                return json.loads(response.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")
            raise GitHubError(f"GitHub API error {exc.code} for {url}: {body}") from exc
        except urllib.error.URLError as exc:
            raise GitHubError(f"Could not reach GitHub API for {url}: {exc}") from exc


def parse_owner_repo(value: str) -> tuple[str, str]:
    cleaned = value.strip().removesuffix(".git")
    if cleaned.startswith("https://github.com/"):
        cleaned = cleaned.removeprefix("https://github.com/")
    if cleaned.startswith("git@github.com:"):
        cleaned = cleaned.removeprefix("git@github.com:")
    parts = [part for part in cleaned.split("/") if part]
    if len(parts) != 2:
        raise ValueError("Repository must look like owner/repo or a GitHub repository URL")
    return parts[0], parts[1]
