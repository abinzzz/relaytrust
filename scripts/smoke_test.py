from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from relaytrust.detector import DetectionRequest, build_report


def main() -> None:
    report = build_report(
        DetectionRequest(
            protocol="anthropic",
            base_url="https://relay.example.com",
            model="claude-sonnet-4-6",
            mode="standard",
        )
    )

    assert report["id"]
    assert 0 <= report["score"] <= 100
    assert report["verdict"] in {"verified", "watch", "marginal", "failed"}
    assert len(report["checks"]) >= 5
    assert report["privacy"]["api_key_persisted"] is False

    print("smoke_test: ok")
    print(f"report_id: {report['id']}")
    print(f"verdict: {report['verdict']}")
    print(f"score: {report['score']}")


if __name__ == "__main__":
    main()
