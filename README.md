# RelayTrust

RelayTrust is an AI API relay verification and monitoring platform. It helps developers check whether an API relay is really serving the model it claims, whether advanced capabilities were stripped, whether token usage is honest, and whether the relay stays reliable over time.

This repository is the first product scaffold for a Veridrop-inspired site with a different direction:

- one-time relay verification;
- shareable trust reports;
- public relay reputation directory;
- private monitoring for teams;
- API, CLI, and CI integrations over time.

## Why This Exists

AI API relays can be useful for cost, routing, and access. They can also be risky:

- claimed models may be swapped for cheaper backends;
- long-context windows may be silently truncated;
- tool calling, PDF, structured output, or thinking metadata may be removed;
- token usage may be inconsistent with official protocol behavior;
- a relay can pass today and degrade tomorrow.

RelayTrust treats relay quality as a security and procurement problem, not just a one-off benchmark.

## MVP Scope

The first build focuses on a working product shell:

- `/web` contains a polished static UI prototype.
- `/src/relaytrust` contains a zero-dependency Python mock verification service.
- `/docs` captures the business model, product strategy, detection roadmap, and UI direction.

The current detector service returns deterministic demo reports. Real network probes should be added behind the detector interfaces in later milestones.

## Quick Start

Run the static site:

```bash
python3 -m http.server 8080 -d web
```

Then open:

```text
http://localhost:8080
```

Run the mock API service:

```bash
PYTHONPATH=src python3 -m relaytrust.server
```

Then test:

```bash
curl -X POST http://localhost:8787/api/detect \
  -H "content-type: application/json" \
  -d '{"protocol":"anthropic","base_url":"https://relay.example.com","model":"claude-sonnet-4-6","mode":"standard"}'
```

Run smoke checks:

```bash
python3 scripts/smoke_test.py
```

Publish after creating an empty GitHub repository:

```bash
scripts/publish_to_github.sh git@github.com:YOUR_NAME/relaytrust.git
```

## Product Position

RelayTrust is not only a detector. The intended product is:

> A trust layer for teams that buy, route through, or depend on third-party AI API relays.

The platform should answer four questions:

1. Is this relay serving the claimed model?
2. Which capabilities are missing or downgraded?
3. Is the protocol behavior compatible with the official provider?
4. Has trust changed over time?

## Planned Pages

- Detect: run a verification.
- Report: inspect and share evidence.
- Directory: public relay reputation and history.
- Monitor: private relay health checks and alerts.
- Compare: evaluate multiple relays side by side.
- Methodology: transparent scoring and probe design.
- Pricing: free, pro, team, and enterprise plans.

## Monetization

RelayTrust is designed around a freemium SaaS model:

- Free: public one-time checks.
- Pro: private reports, higher limits, long-context probes, exports.
- Team: monitoring, alerts, workspaces, CI checks, API access.
- Enterprise: private deployment, SSO, audit logs, custom probes.

See [docs/business-model.md](docs/business-model.md).

## Repository Structure

```text
.
├── docs/
│   ├── business-model.md
│   ├── detection-roadmap.md
│   ├── product-brief.md
│   └── ui-direction.md
├── scripts/
│   └── smoke_test.py
├── src/
│   └── relaytrust/
│       ├── __init__.py
│       ├── detector.py
│       └── server.py
└── web/
    ├── app.js
    ├── index.html
    └── styles.css
```

## License

This scaffold is currently private-project friendly. Choose a final license before publishing publicly.
