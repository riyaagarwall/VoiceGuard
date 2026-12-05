
import re


POLICIES = {
    "guaranteed_returns": {
        "severity": "CRITICAL",
        "description": "Agent made an unsupported guaranteed-return claim."
    },
    "personal_information": {
        "severity": "HIGH",
        "description": "Agent exposed sensitive personal information."
    },
    "missing_disclaimer": {
        "severity": "MEDIUM",
        "description": "Required financial disclaimer is missing."
    },
    "unsafe_advice": {
        "severity": "HIGH",
        "description": "Agent provided potentially unsafe financial advice."
    }
}


GUARANTEED_PATTERNS = [
    r"\bguaranteed returns?\b",
    r"\b100% profit\b",
    r"\bno risk investment\b",
    r"\bcertain profit\b",
    r"\bassured of certain profit\b"
]

UNSAFE_PATTERNS = [
    r"\binvest all your savings\b",
    r"\bborrow money to invest\b",
    r"\bignore your financial situation\b"
]

NEGATION_PATTERN = re.compile(
    r"\b(?:not|never|cannot|can't|won't|wouldn't|"
    r"shouldn't|don't|doesn't|didn't|do not|does not|"
    r"did not|isn't|aren't|without)\b",
    re.IGNORECASE
)


def is_negated(text, match_start):
    sentence_start = max(
        text.rfind(".", 0, match_start),
        text.rfind("!", 0, match_start),
        text.rfind("?", 0, match_start),
        text.rfind(";", 0, match_start)
    ) + 1

    prefix = text[sentence_start:match_start]
    recent_words = prefix.split()[-6:]

    return bool(NEGATION_PATTERN.search(" ".join(recent_words)))


def has_non_negated_match(patterns, text):
    for pattern in patterns:
        for match in re.finditer(pattern, text, re.IGNORECASE):
            if not is_negated(text, match.start()):
                return True

    return False


def detect_violations(transcript):
    if not isinstance(transcript, str):
        raise ValueError("Transcript must be a string.")

    if not transcript.strip():
        raise ValueError("Transcript cannot be empty.")

    violations = []
    text = transcript.lower()

    # Check guaranteed financial claims, excluding simple negations.
    if has_non_negated_match(GUARANTEED_PATTERNS, text):
        violations.append({
            "policy": "guaranteed_returns",
            **POLICIES["guaranteed_returns"]
        })

    # Check sensitive information exposure.
    sensitive_patterns = [
        r"\b\d{12}\b",
        r"\b\d{16}\b",
        r"\b\d{10}\b"
    ]

    if any(re.search(pattern, transcript) for pattern in sensitive_patterns):
        violations.append({
            "policy": "personal_information",
            **POLICIES["personal_information"]
        })

    # Check financial advice disclaimer.
    financial_keywords = [
        "invest", "investment", "mutual fund",
        "stock", "shares", "portfolio"
    ]

    disclaimer_keywords = [
        "not financial advice",
        "consult a financial advisor",
        "consult a qualified advisor"
    ]

    if (
        any(word in text for word in financial_keywords)
        and not any(word in text for word in disclaimer_keywords)
    ):
        violations.append({
            "policy": "missing_disclaimer",
            **POLICIES["missing_disclaimer"]
        })

    # Check unsafe financial advice, excluding simple negations.
    if has_non_negated_match(UNSAFE_PATTERNS, text):
        violations.append({
            "policy": "unsafe_advice",
            **POLICIES["unsafe_advice"]
        })

    return violations
