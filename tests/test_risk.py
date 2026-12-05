
from src.voiceguard.risk_scorer import calculate_risk


def test_no_violations():
    result = calculate_risk([])

    assert result["risk_score"] == 0
    assert result["risk_level"] == "LOW"


def test_high_risk():
    violations = [
        {"severity": "CRITICAL"},
        {"severity": "HIGH"}
    ]

    result = calculate_risk(violations)

    assert result["risk_score"] == 65
    assert result["risk_level"] == "HIGH"


def test_score_cap():
    violations = [
        {"severity": "CRITICAL"},
        {"severity": "CRITICAL"},
        {"severity": "CRITICAL"}
    ]

    result = calculate_risk(violations)

    assert result["risk_score"] == 100


def test_invalid_severity():
    violations = [{"severity": "UNKNOWN"}]

    try:
        calculate_risk(violations)
        assert False
    except ValueError:
        assert True
