# oss-maintainer-kit

Small command-line tools for open-source maintainers who want a lightweight, auditable way to review repository health before using coding agents for triage, review, or release work.

The first version focuses on GitHub repository snapshots:

- public repo metadata
- open issue and PR counts
- recent activity signals
- maintainer workload notes
- a Markdown report that can be used as context for Codex, ChatGPT, or another coding agent

This project is intentionally simple. It does not require write access to a repository and it does not post comments, label issues, or modify GitHub state.

## Install locally

```bash
python -m pip install -e .
```

## Usage

```bash
oss-maintainer-kit audit NousResearch/hermes-agent
oss-maintainer-kit audit NousResearch/hermes-agent --limit 5 --output report.md
```

Optional environment variable:

```bash
export GITHUB_TOKEN=...
```

A token increases GitHub API limits but is not required for public repositories.

## Why this exists

Maintainers need help, but agentic automation should stay legible. Before asking an AI tool to triage issues or review code, a maintainer should know what repository context is being handed over, what permissions are involved, and what work is safe to automate.

This kit starts with read-only repo audits and can grow toward:

- issue triage prep
- PR review context packs
- release checklist generation
- security review preflight notes
- maintainer workload reports

## Safety model

Current version:

- read-only GitHub API calls
- no destructive actions
- no repository scanning beyond public metadata, issues, and PRs
- no claim that generated reports are complete security reviews

Future write actions should be explicit, logged, and approval-gated.

## License

MIT
