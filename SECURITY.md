# Security

This project is read-only by default.

Current behavior:

- reads public GitHub repo metadata, issues, and pull requests
- uses `GITHUB_TOKEN` only to raise GitHub API limits when provided
- does not post comments, add labels, scan private code, or modify repositories

## Reporting issues

If you find a security issue, please open a GitHub issue if it is safe to discuss publicly.

If the issue involves a token leak, private repo data, or anything that should not be public, contact the maintainer directly first.

## Permission rule

Do not use this project to audit, scan, or automate repositories you are not allowed to review.

Read-only does not mean permissionless. Maintainer trust matters.
