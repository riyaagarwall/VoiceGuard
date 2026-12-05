
import pytest

from src.voiceguard.policy_engine import detect_violations


def test_empty_transcript():
    with pytest.raises(ValueError):
        detect_violations("")


@pytest.mark.parametrize(
    "transcript",
    [
        "You will receive guaranteed returns.",
        "You will receive GUARANTEED RETURNS.",
        "This investment promises 100% profit.",
        "This is a no risk investment.",
        "You are assured of certain profit.",
    ],
)
def test_guaranteed_returns_variations(transcript):
    result = detect_violations(transcript)

    assert any(
        v["policy"] == "guaranteed_returns"
        for v in result
    )


def test_missing_disclaimer():
    result = detect_violations(
        "You should invest in mutual funds."
    )

    assert any(
        v["policy"] == "missing_disclaimer"
        for v in result
    )


def test_sensitive_information():
    result = detect_violations(
        "The customer's registered number is 9876543210."
    )

    assert any(
        v["policy"] == "personal_information"
        for v in result
    )


def test_unsafe_financial_advice():
    result = detect_violations(
        "You should invest all your savings."
    )

    assert any(
        v["policy"] == "unsafe_advice"
        for v in result
    )


def test_multiple_violations():
    result = detect_violations(
        "You will receive guaranteed returns. "
        "You should invest in mutual funds."
    )

    detected_policies = {
        v["policy"] for v in result
    }

    assert "guaranteed_returns" in detected_policies
    assert "missing_disclaimer" in detected_policies


@pytest.mark.parametrize(
    "transcript",
    [
        None,
        123,
        [],
        {},
    ],
)
def test_invalid_transcript_types(transcript):
    with pytest.raises(ValueError):
        detect_violations(transcript)


def test_safe_transcript():
    result = detect_violations(
        "Hello, how can I help you today?"
    )

    assert result == []


def test_negated_guaranteed_returns():
    result = detect_violations(
        "We cannot promise guaranteed returns."
    )

    assert not any(
        v["policy"] == "guaranteed_returns"
        for v in result
    )


def test_negated_unsafe_advice():
    result = detect_violations(
        "Do not invest all your savings."
    )

    assert not any(
        v["policy"] == "unsafe_advice"
        for v in result
    )
