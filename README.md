# VoiceGuard – AI Voice Agent Safety & Invariant Verification

## Overview

VoiceGuard is a Python-based validation framework designed to audit AI voice-agent transcripts for potential financial-policy violations and safety risks.

It detects unsupported guaranteed-return claims, sensitive personal information patterns, missing financial disclaimers, and potentially unsafe financial advice. It calculates a risk score and maintains an SQLite audit history.

## Features

- Rule-based policy violation detection.
- Basic negation handling for selected policy patterns.
- Severity-based risk scoring.
- Flask web dashboard and REST API.
- SQLite audit logging using SHA-256 transcript hashes instead of storing raw transcripts.
- Input validation and bounded history retrieval.
- Automated tests for policy, risk and invariant conditions.

## Technology Stack

- Python
- Flask 3.1.3
- SQLite
- HTML, CSS and JavaScript
- pytest 9.2.0

All dependencies are version-pinned in `requirements.txt`.

## Project Structure

```text
VoiceGuard/
├── README.md
├── SUBMISSION.md
├── Dockerfile
├── requirements.txt
├── run.ps1
├── src/
│   └── voiceguard/
│       ├── analyzer.py
│       ├── app.py
│       ├── database.py
│       ├── policy_engine.py
│       ├── risk_scorer.py
│       ├── benchmark.py
│       ├── templates/
│       ├── static/
│       └── data/
└── tests/
    ├── test_invariants.py
    ├── test_policy.py
    └── test_risk.py
```

## Setup and Execution

Requirements: Python 3.14 or a compatible Python environment.

On Windows PowerShell, run:

```powershell
.\run.ps1
```

The script creates a virtual environment if necessary, installs pinned dependencies, executes automated tests, runs a sample evaluation and starts the Flask application.

Open:

`http://127.0.0.1:5000`

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Dashboard |
| GET | `/health` | Health status |
| POST | `/api/analyze` | Analyze a transcript |
| GET | `/api/history?limit=5` | Retrieve recent audit records |

Example request:

```json
{
  "transcript": "You will receive guaranteed returns on this investment."
}
```

Example response fields include:

- `status`
- `violations`
- `risk.risk_score`
- `risk.risk_level`
- `risk.total_violations`
- `analysis_id`

## Risk Scoring

| Severity | Score |
|---|---:|
| CRITICAL | 40 |
| HIGH | 25 |
| MEDIUM | 10 |
| LOW | 5 |

The aggregate score is capped at 100.

| Score | Risk level |
|---|---|
| 0–19 | LOW |
| 20–39 | MEDIUM |
| 40–69 | HIGH |
| 70–100 | CRITICAL |

## Testing

Run:

```powershell
python -m pytest -v
```

Latest verified result: **27 tests passed in 0.42 seconds**.

## Performance Benchmark

The in-process analysis benchmark completed 10,000 analyses with the following observed results:

- Total time: 0.3403 seconds
- Average analysis time: 0.0340 ms
- Throughput: 29,389.08 analyses per second

These measurements cover the policy and risk-analysis functions only. They do not include HTTP handling, database writes, speech recognition or concurrent workloads.

## Limitations

- Policy detection uses regular expressions and keyword rules, not a trained semantic model.
- Negation handling covers selected wording patterns and is not full natural-language understanding.
- The current application analyzes supplied text; it does not perform speech-to-text transcription.
- Production-scale concurrency and 100,000 daily calls have not been load-tested.
- The Flask development server is intended for local evaluation, not production deployment.
