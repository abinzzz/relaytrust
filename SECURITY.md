# Security Policy

RelayTrust handles sensitive relay configuration and API credentials. The current repository contains a demo detector only; real probe implementations must preserve the following rules.

## Credential Handling

- Do not persist API keys.
- Do not write API keys into report JSON, logs, screenshots, or error traces.
- Redact credentials before displaying or exporting any report.
- Prefer local-agent or self-hosted modes for sensitive enterprise keys.

## Reporting A Vulnerability

If you find a security issue, do not open a public issue with exploit details or secrets. Contact the maintainer privately once a contact channel is published.

Until a public contact exists, keep the report local and open a minimal issue saying that a private security contact is needed.

## Scope

Security-sensitive areas include:

- API key collection and memory handling;
- report generation;
- logs and telemetry;
- public report sharing;
- local-agent upload flows;
- probe request construction;
- dependency and CI configuration.

## Design Principle

RelayTrust must earn trust by making evidence visible while keeping credentials invisible.
