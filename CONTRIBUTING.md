# Contributing

RelayTrust is currently an early product scaffold. Contributions should make the project more useful as an AI API relay verification and monitoring platform.

## Good First Areas

- Real provider probe adapters.
- Report schema improvements.
- UI states for running, failed, and saved reports.
- Monitoring data model.
- CI and CLI workflows.
- Documentation for safe API key handling.

## Local Checks

Run:

```bash
python3 scripts/smoke_test.py
python3 -m py_compile src/relaytrust/__init__.py src/relaytrust/detector.py src/relaytrust/server.py scripts/smoke_test.py
```

## Security Rules

- Never commit API keys.
- Redact relay credentials in reports and issues.
- Keep probe evidence specific and reproducible.
- Avoid claims that imply certainty beyond the evidence.

## Commit Style

Use short, direct commit messages:

```text
Add OpenAI protocol probe scaffold
Document monitoring pricing
Fix report score color
```
