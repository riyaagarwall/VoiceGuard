
SEVERITY_SCORES = {
    "CRITICAL": 40,
    "HIGH": 25,
    "MEDIUM": 10,
    "LOW": 5
}


def calculate_risk(violations):
    if not isinstance(violations, list):
        raise ValueError("Violations must be a list.")

    score = 0

    for violation in violations:
        if not isinstance(violation, dict):
            raise ValueError("Each violation must be a dictionary.")

        severity = violation.get("severity")

        if severity not in SEVERITY_SCORES:
            raise ValueError(f"Unknown severity: {severity}")

        score += SEVERITY_SCORES[severity]

    score = min(score, 100)

    if score >= 70:
        level = "CRITICAL"
    elif score >= 40:
        level = "HIGH"
    elif score >= 20:
        level = "MEDIUM"
    else:
        level = "LOW"

    return {
        "risk_score": score,
        "risk_level": level,
        "total_violations": len(violations)
    }
