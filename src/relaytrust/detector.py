"""Deterministic detector scaffold for the RelayTrust MVP.

The current implementation is intentionally offline and safe: it produces a
realistic report shape without sending requests to user-provided relays.
Provider-specific network probes can be added behind this module later.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from hashlib import sha256
from typing import Any


@dataclass(frozen=True)
class Check:
    name: str
    category: str
    score: int
    status: str
    evidence: str
    risk: str


@dataclass(frozen=True)
class DetectionRequest:
    protocol: str
    base_url: str
    model: str
    mode: str = "standard"


def build_report(request: DetectionRequest) -> dict[str, Any]:
    """Build a deterministic demo report for a relay verification request."""

    normalized_protocol = request.protocol.lower().strip() or "openai"
    normalized_mode = request.mode.lower().strip() or "standard"
    seed = _stable_seed(
        "|".join(
            [
                normalized_protocol,
                request.base_url.strip().lower(),
                request.model.strip().lower(),
                normalized_mode,
            ]
        )
    )

    checks = _checks_for(normalized_protocol, seed)
    score = round(sum(check.score for check in checks) / len(checks))
    verdict = _verdict_for(score, checks)
    report_id = sha256(f"{seed}:{request.base_url}:{request.model}".encode()).hexdigest()[:12]

    return {
        "id": report_id,
        "created_at": datetime.now(timezone.utc).isoformat(),
        "protocol": normalized_protocol,
        "mode": normalized_mode,
        "target": {
            "base_url": request.base_url,
            "model": request.model,
        },
        "score": score,
        "verdict": verdict,
        "summary": _summary_for(verdict, score),
        "checks": [asdict(check) for check in checks],
        "next_actions": _next_actions_for(verdict),
        "privacy": {
            "api_key_persisted": False,
            "report_redacted": True,
            "demo_mode": True,
        },
    }


def _checks_for(protocol: str, seed: int) -> list[Check]:
    common = [
        _check("Model consistency", "authenticity", seed, 0, "response.model matched requested family"),
        _check("Streaming shape", "protocol", seed, 1, "SSE event order looked compatible"),
        _check("Usage accounting", "protocol", seed, 2, "usage fields were present and plausible"),
        _check("Tool calling", "capability", seed, 3, "tool call structure returned expected IDs"),
        _check("Latency stability", "reliability", seed, 4, "p95 latency stayed inside demo threshold"),
    ]

    if protocol == "anthropic":
        return [
            _check("Thinking signature", "authenticity", seed, 5, "signature field was present in demo evidence"),
            _check("PDF extraction", "capability", seed, 6, "PDF probe returned the hidden marker"),
            *common,
        ]

    if protocol == "gemini":
        return [
            _check("Thinking metadata", "authenticity", seed, 5, "thinking metadata followed Gemini-compatible shape"),
            _check("Structured output", "capability", seed, 6, "strict JSON schema response stayed valid"),
            *common,
        ]

    return [
        _check("Backend fingerprint", "authenticity", seed, 5, "no cross-provider usage residue found"),
        _check("Structured output", "capability", seed, 6, "strict JSON schema response stayed valid"),
        *common,
    ]


def _check(name: str, category: str, seed: int, offset: int, good_evidence: str) -> Check:
    bucket = (seed + offset * 17) % 100
    if bucket >= 22:
        return Check(
            name=name,
            category=category,
            score=92 - (bucket % 9),
            status="pass",
            evidence=good_evidence,
            risk="No immediate action needed.",
        )

    if bucket >= 9:
        return Check(
            name=name,
            category=category,
            score=62 + (bucket % 8),
            status="warn",
            evidence=f"{good_evidence}, but one field drifted from baseline",
            risk="Monitor before routing production traffic.",
        )

    return Check(
        name=name,
        category=category,
        score=28 + bucket,
        status="fail",
        evidence=f"{name} failed the demo baseline comparison",
        risk="Treat this relay as high risk until retested.",
    )


def _stable_seed(value: str) -> int:
    digest = sha256(value.encode()).hexdigest()
    return int(digest[:8], 16) % 100


def _verdict_for(score: int, checks: list[Check]) -> str:
    failed_authenticity = any(
        check.status == "fail" and check.category == "authenticity" for check in checks
    )
    if failed_authenticity:
        return "failed"
    if score >= 85:
        return "verified"
    if score >= 70:
        return "watch"
    if score >= 50:
        return "marginal"
    return "failed"


def _summary_for(verdict: str, score: int) -> str:
    summaries = {
        "verified": "Relay behavior is consistent with the selected model family in this demo report.",
        "watch": "Relay mostly passed, but some evidence should be monitored before heavy production use.",
        "marginal": "Relay has meaningful gaps. Use only after reviewing failed or weak checks.",
        "failed": "Relay failed a critical trust check in this demo report.",
    }
    return f"{summaries[verdict]} Trust score: {score}/100."


def _next_actions_for(verdict: str) -> list[str]:
    if verdict == "verified":
        return [
            "Save this relay for scheduled monitoring.",
            "Run a full probe before high-volume production traffic.",
            "Export the report for internal review.",
        ]

    if verdict == "watch":
        return [
            "Retest with full mode.",
            "Enable monitoring for protocol drift.",
            "Compare against at least one alternate relay.",
        ]

    return [
        "Do not route sensitive production traffic yet.",
        "Ask the relay provider for protocol and model evidence.",
        "Retest with a direct official API baseline if available.",
    ]
