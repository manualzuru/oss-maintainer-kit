from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Any

from .github import GitHubClient


@dataclass(frozen=True)
class RepoAudit:
    owner: str
    repo: str
    metadata: dict[str, Any]
    open_issues: list[dict[str, Any]]
    open_prs: list[dict[str, Any]]

    def to_markdown(self) -> str:
        full_name = self.metadata.get("full_name", f"{self.owner}/{self.repo}")
        lines = [
            f"# Maintainer audit: {full_name}",
            "",
            f"Generated: {datetime.now(timezone.utc).isoformat(timespec='seconds')}",
            "",
            "## Repository",
            "",
            f"- URL: {self.metadata.get('html_url', '')}",
            f"- Description: {self.metadata.get('description') or 'No description'}",
            f"- Stars: {self.metadata.get('stargazers_count', 0)}",
            f"- Forks: {self.metadata.get('forks_count', 0)}",
            f"- Watchers/subscribers: {self.metadata.get('subscribers_count', 0)}",
            f"- Open issues and PRs: {self.metadata.get('open_issues_count', 0)}",
            f"- Default branch: {self.metadata.get('default_branch', '')}",
            f"- Last pushed: {self.metadata.get('pushed_at', '')}",
            "",
            "## Open pull requests sampled",
            "",
        ]
        lines.extend(_items_to_lines(self.open_prs))
        lines.extend(["", "## Open issues sampled", ""])
        lines.extend(_items_to_lines(self.open_issues))
        lines.extend([
            "",
            "## Maintainer workflow notes",
            "",
            "- Use this report as read-only context for agent-assisted triage or review.",
            "- Verify every generated code change with tests before opening or merging a PR.",
            "- Do not run security scans or automated review on repositories without permission.",
        ])
        return "\n".join(lines).strip() + "\n"


def run_audit(owner: str, repo: str, limit: int = 10, client: GitHubClient | None = None) -> RepoAudit:
    client = client or GitHubClient.from_env()
    metadata = client.get(f"/repos/{owner}/{repo}")
    open_prs = client.get(
        f"/repos/{owner}/{repo}/pulls",
        {"state": "open", "per_page": max(1, min(limit, 100)), "sort": "updated", "direction": "desc"},
    )
    open_issues = client.get(
        f"/repos/{owner}/{repo}/issues",
        {"state": "open", "per_page": max(1, min(limit, 100)), "sort": "updated", "direction": "desc"},
    )
    open_issues = [item for item in open_issues if "pull_request" not in item]
    return RepoAudit(owner=owner, repo=repo, metadata=metadata, open_issues=open_issues, open_prs=open_prs)


def _items_to_lines(items: list[dict[str, Any]]) -> list[str]:
    if not items:
        return ["- None found in sample."]
    lines: list[str] = []
    for item in items:
        number = item.get("number")
        title = item.get("title", "Untitled")
        url = item.get("html_url", "")
        updated = item.get("updated_at", "")
        lines.append(f"- #{number}: {title} ({updated})")
        if url:
            lines.append(f"  - {url}")
    return lines
