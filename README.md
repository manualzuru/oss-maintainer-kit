# oss-maintainer-kit

Read-only tools for open-source maintainers who want better context before using Codex or other coding agents.

The first version creates a simple GitHub repo audit. It pulls public repo metadata, samples open PRs and issues, then writes a Markdown report you can hand to an agent before triage, review, docs work, or release prep.

It is intentionally boring and safe: no labels, no comments, no write access, no surprise automation.

## Install locally

```bash
python -m pip install -e .
```

## Usage

```bash
oss-maintainer-kit audit NousResearch/hermes-agent
oss-maintainer-kit audit NousResearch/hermes-agent --limit 5 --output report.md
```

Optional:

```bash
export GITHUB_TOKEN=***
```

A token raises GitHub API limits. Public repos work without one.

## What the report includes

- repo URL and description
- stars, forks, watchers, open issue/PR count
- default branch and last push
- sampled open pull requests
- sampled open issues
- safety notes for agent-assisted maintainer work

## Why I am building this

Maintainers need help, but agents need boundaries.

Before I ask Codex or another agent to touch a repo, I want a clean picture of what the repo is, what is active, and what work is safe to automate. This project starts with read-only reports and can grow into issue triage packs, PR review context, release checklists, and docs cleanup flows.

The goal is simple: help maintainers move faster without giving agents unsafe power by default.

## Safety model

Current version:

- read-only GitHub API calls
- no repo writes
- no comments or labels
- no security scanning without permission
- no claim that a generated report is a full review

Future write actions should be explicit, logged, and approval-gated.

## Roadmap

- `application-context`: create a Codex-ready context pack for a repo
- issue triage prep with labels suggested locally only
- PR review prep with changed-file summaries
- release checklist generation
- SECURITY and CONTRIBUTING checks

## Development

```bash
python -m pip install -e . pytest
pytest -q
```

## License

MIT
