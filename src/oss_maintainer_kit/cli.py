from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .audit import run_audit
from .github import GitHubError, parse_owner_repo


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="oss-maintainer-kit")
    sub = parser.add_subparsers(dest="command", required=True)

    audit = sub.add_parser("audit", help="Create a read-only Markdown audit for a public GitHub repository")
    audit.add_argument("repository", help="owner/repo or GitHub repository URL")
    audit.add_argument("--limit", type=int, default=10, help="Number of open issues/PRs to sample")
    audit.add_argument("--output", "-o", help="Write Markdown report to this path instead of stdout")
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "audit":
        try:
            owner, repo = parse_owner_repo(args.repository)
            report = run_audit(owner, repo, limit=args.limit).to_markdown()
        except (ValueError, GitHubError) as exc:
            print(f"error: {exc}", file=sys.stderr)
            return 2

        if args.output:
            Path(args.output).write_text(report, encoding="utf-8")
        else:
            print(report, end="")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
