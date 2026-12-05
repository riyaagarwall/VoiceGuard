
from src.voiceguard.policy_engine import detect_violations
from src.voiceguard.risk_scorer import calculate_risk


def analyze_transcript(transcript):
    violations = detect_violations(transcript)

    risk = calculate_risk(violations)

    return {
        "status": "success",
        "violations": violations,
        "risk": risk
    }
