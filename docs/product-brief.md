# Product Brief

## Working Name

RelayTrust

## One-Line Promise

Verify AI API relays before they enter production, then monitor whether they stay trustworthy.

## Core Audience

- independent developers using AI API relays to reduce cost;
- AI SaaS teams routing customer traffic through third-party relays;
- engineering teams comparing relay vendors;
- procurement or security teams reviewing AI infrastructure suppliers;
- relay providers that want transparent public trust evidence.

## Problem

AI API relays can claim to provide Claude, GPT, Gemini, DeepSeek, or other models while actually routing to cheaper or weaker backends. Even honest relays may accidentally strip capabilities, break streaming, truncate long context, or return protocol-incompatible fields.

Developers need evidence, not marketing claims.

## Product Thesis

The winning product is not just "run a probe once." It is a trust system:

- one-time verification for discovery;
- public reputation for market pressure;
- private monitoring for production safety;
- integrations for teams that need automated gates.

## MVP User Flow

1. User selects a protocol.
2. User enters base URL, model, and API key.
3. User picks quick, standard, full, or long-context mode.
4. RelayTrust runs probes.
5. User receives a score, verdict, evidence, and shareable report.
6. User can save the relay for monitoring.

## Differentiators

- monitoring-first posture instead of one-off report only;
- trust history per relay domain;
- privacy modes: online, local agent, enterprise self-hosted;
- procurement-friendly evidence and exports;
- CI and API integration for engineering teams;
- transparent scoring methodology.

## Trust Principles

- Never persist API keys.
- Make scoring rules inspectable.
- Separate paid certification from score calculation.
- Show recent verification timestamp on every badge.
- Prefer evidence over broad claims.
