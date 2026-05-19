"""
End-to-end demo using synthetic HVAC equipment data.
Set ANTHROPIC_API_KEY before running.
"""
import json
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from agents.validator import ValidatorAgent
from agents.curator import CuratorAgent
from agents.analyzer import AnalyzerAgent
from agents.reporter import ReporterAgent


SAMPLE_RECORDS = [
    {
        "unit_id": "HVAC-001",
        "model": "Carrier 50XC",
        "manufacturer": "Carrier",
        "install_date": "2012-03-15",
        "operating_hours": 43500,
        "last_service": "2024-06-01",
        "refrigerant": "R-22",
        "reported_issue": "unusual noise during startup, efficiency drop",
    },
    {
        "unit_id": "HVAC-002",
        "model": "Trane XR15",
        "manufacturer": "Trane",
        "install_date": "2021-08-10",
        "operating_hours": 8200,
        "last_service": "2025-01-15",
        "refrigerant": "R-410A",
        "reported_issue": "none",
    },
]


def run_pipeline(record: dict) -> None:
    print(f"\n{'='*60}")
    print(f"Processing: {record['unit_id']}")
    print("=" * 60)

    validator = ValidatorAgent()
    validation = validator.run(record)
    print(f"[Validator] Score: {validation.score:.0%} | Passed: {validation.passed}")
    if validation.warnings:
        for w in validation.warnings:
            print(f"  WARNING: {w}")

    if not validation.passed:
        print("[Pipeline] Stopped — critical data missing.")
        return

    curator = CuratorAgent()
    chunks = curator.run(record)
    print(f"[Curator]   Retrieved {len(chunks)} knowledge chunks")

    analyzer = AnalyzerAgent()
    analysis = analyzer.run(record, chunks, validation.score)
    print(f"[Analyzer]  Condition: {analysis.get('condition')} | Confidence: {analysis.get('confidence', 0):.0%}")

    reporter = ReporterAgent()
    report = reporter.run(record, analysis, validation.score, chunks)

    print("\n" + report.to_markdown())
    print("\n[JSON Output]")
    print(json.dumps(report.to_dict(), indent=2))


if __name__ == "__main__":
    for record in SAMPLE_RECORDS:
        run_pipeline(record)
