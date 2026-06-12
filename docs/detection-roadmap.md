# Detection Roadmap

## Stage 1: Product Shell

Status: current scaffold.

- static UI prototype;
- deterministic demo report generation;
- scoring language and report shape;
- documentation for business model and product direction.

## Stage 2: Real Probe Interfaces

Add provider-specific detector modules.

Recommended protocols:

- Anthropic Messages API;
- OpenAI Chat Completions and Responses API;
- Gemini OpenAI-compatible API;
- DeepSeek OpenAI-compatible API;
- OpenRouter-style aggregators.

## Stage 3: Evidence Categories

Authenticity:

- model field consistency;
- identity and behavior probes;
- provider-specific metadata;
- backend fingerprint leaks;
- thinking or reasoning metadata where available.

Capability:

- tool calling;
- structured output;
- PDF or file input;
- image input;
- streaming;
- reasoning or thinking mode;
- context window depth.

Protocol:

- response field shape;
- ID prefixes;
- SSE event order;
- usage accounting;
- error shape;
- retry behavior.

Reliability:

- latency distribution;
- timeout rate;
- transient error rate;
- streaming first-token latency;
- day-over-day score drift.

## Stage 4: Monitoring

- saved relay inventory;
- scheduled lightweight probes;
- alert policies;
- report history;
- regression detection;
- domain-level public trust timeline.

## Stage 5: Local Agent

Create a local runner so users can test with keys that never leave their machine.

Architecture:

- web dashboard creates probe plan;
- local agent runs probes;
- user decides whether to upload redacted results;
- enterprise can keep everything private.

## Stage 6: CI And API

- GitHub Action;
- CLI;
- REST API;
- webhook alert destinations;
- JSON report schema;
- policy checks such as "fail build if relay score below 85."
