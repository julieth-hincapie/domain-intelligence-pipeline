import anthropic
import json


ANALYSIS_TOOL = {
    "name": "equipment_diagnosis",
    "description": "Structured diagnosis of equipment condition based on data and domain knowledge.",
    "input_schema": {
        "type": "object",
        "properties": {
            "condition": {
                "type": "string",
                "enum": ["good", "requires_attention", "critical"],
            },
            "confidence": {"type": "number", "minimum": 0, "maximum": 1},
            "primary_finding": {"type": "string"},
            "recommendations": {
                "type": "array",
                "items": {"type": "string"},
                "minItems": 1,
                "maxItems": 5,
            },
            "knowledge_sources_used": {
                "type": "array",
                "items": {"type": "string"},
            },
        },
        "required": ["condition", "confidence", "primary_finding", "recommendations"],
    },
}


class AnalyzerAgent:
    def __init__(self):
        self.client = anthropic.Anthropic()

    def run(self, record: dict, context_chunks: list[dict], validation_score: float) -> dict:
        context_text = "\n\n".join(
            f"[{c['id']}] {c['text']}" for c in context_chunks
        )

        prompt = f"""You are an equipment diagnostics expert. Analyze this equipment record and provide a structured diagnosis.

EQUIPMENT RECORD:
{json.dumps(record, indent=2)}

DATA QUALITY SCORE: {validation_score:.0%}

DOMAIN KNOWLEDGE CONTEXT:
{context_text}

Based on the equipment data and the knowledge base context, provide your diagnosis using the equipment_diagnosis tool."""

        response = self.client.messages.create(
            model="claude-sonnet-4-6",
            max_tokens=1024,
            tools=[ANALYSIS_TOOL],
            tool_choice={"type": "tool", "name": "equipment_diagnosis"},
            messages=[{"role": "user", "content": prompt}],
        )

        for block in response.content:
            if block.type == "tool_use" and block.name == "equipment_diagnosis":
                return block.input

        return {}
