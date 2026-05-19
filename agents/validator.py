from dataclasses import dataclass


REQUIRED_FIELDS = ["unit_id", "model", "manufacturer", "install_date", "operating_hours"]
CRITICAL_FIELDS = ["unit_id", "model"]


@dataclass
class ValidationResult:
    passed: bool
    score: float  # 0.0 - 1.0
    missing_required: list[str]
    missing_critical: list[str]
    warnings: list[str]


class ValidatorAgent:
    def run(self, record: dict) -> ValidationResult:
        missing_required = [f for f in REQUIRED_FIELDS if not record.get(f)]
        missing_critical = [f for f in CRITICAL_FIELDS if not record.get(f)]
        warnings = []

        if record.get("operating_hours", 0) > 50000:
            warnings.append("operating_hours exceeds expected service life (50,000 hrs)")

        score = 1.0 - (len(missing_required) / len(REQUIRED_FIELDS))
        passed = len(missing_critical) == 0 and score >= 0.6

        return ValidationResult(
            passed=passed,
            score=round(score, 2),
            missing_required=missing_required,
            missing_critical=missing_critical,
            warnings=warnings,
        )
