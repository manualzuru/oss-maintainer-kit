# Contributing

Thanks for checking this out.

The project is early, so useful contributions are small and concrete:

- clearer repo audit output
- tests for GitHub URL parsing
- safer error messages
- example reports
- docs for maintainer workflows
- ideas for read-only triage and review prep

## Local setup

```bash
python -m pip install -e . pytest
pytest -q
```

## Principles

- Keep the default mode read-only.
- Do not add write actions without an approval gate.
- Prefer plain Markdown outputs that maintainers can inspect.
- Do not hide agent behavior behind magic.
- If a workflow needs repo permission, say that clearly.

## Pull requests

Please keep PRs focused. Include:

- what changed
- why it helps maintainers
- how you tested it
