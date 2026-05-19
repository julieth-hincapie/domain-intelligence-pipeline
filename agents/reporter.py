import json
from dataclasses import dataclass


@dataclass
class Report:
    unit_id: str
    condition: str
    confidence: float
    primary_finding: str
    recommendations: list[str]
    data_quality_score: float
    knowledge_sources: list[str]

    def to_dict(self) -> dict:
        return {
            "unit_id": self.unit_id,
            "condition": self.condition,
            "confidence": self.confidence,
            "primary_finding": self.primary_finding,
            "recommendations": self.recommendations,
            "data_quality_score": self.data_quality_score,
            "knowledge_sources": self.knowledge_sources,
        }

    def to_markdown(self) -> str:
        status_icon = {"good": "✅", "requires_attention": "⚠️", "critical": "🔴"}.get(
            self.condition, "❓"
        )
        lines = [
            f"# Equipment Report — {self.unit_id}",
            f"**Status:** {status_icon} {self.condition.upper().replace('_', ' ')}  ",
            f"**Confidence:** {self.confidence:.0%}  ",
            f"**Data Quality:** {self.data_quality_score:.0%}",
            "",
            f"## Finding",
            self.primary_finding,
            "",
            "## Recommendations",
        ]
        for i, rec in enumerate(self.recommendations, 1):
            lines.append(f"{i}. {rec}")
        if self.knowledge_sources:
            lines += ["", "## Sources", ", ".join(self.knowledge_sources)]
        return "\n".join(lines)


class ReporterAgent:
    def run(self, record: dict, analysis: dict, validation_score: float, context_chunks: list[dict]) -> Report:
        return Report(
            unit_id=record.get("unit_id", "UNKNOWN"),
            condition=analysis.get("condition", "requires_attention"),
            confidence=analysis.get("confidence", 0.0),
            primary_finding=analysis.get("primary_finding", ""),
            recommendations=analysis.get("recommendations", []),
            data_quality_score=validation_score,
            knowledge_sources=[c["id"] for c in context_chunks],
        )
