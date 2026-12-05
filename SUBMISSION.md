# Submission Header: Problem 4 – AI Voice Agent Safety & Invariant Verification

**Candidate Name:** Riya Agarwal
**Institution & Roll Identifier:** VIT Bhopal University – 23BCE11499
**GitHub Repository Link:** https://github.com/riyaagarwall/VoiceGuard
**Target Commit Hash:** a87e7228250bf9c54ea038a1678d63133c945253

## 1. Problem Definition

AI voice agents operating at scale can produce unsafe financial statements, expose sensitive information, or omit required disclaimers. VoiceGuard addresses the need for an automated framework to audit agent transcripts and identify potential policy violations.

## 2. Solution Approach with Use Case

VoiceGuard accepts a transcript, detects potential violations using configurable pattern-based rules, assigns severity levels, and calculates an aggregate risk score capped at 100.

For example, a transcript containing a guaranteed-return claim can trigger a critical policy violation. The result helps an auditor identify conversations that may require review.

## 3. User Interface Design

A Flask-based web dashboard allows users to submit transcripts and view detected violations and risk assessments. REST API endpoints support analysis, health checks and retrieval of recent audit history.

## 4. System Architecture & Technical Approach

The application uses Python and Flask with a modular architecture:

- `policy_engine.py`: Detects policy violations using regular expressions and selected negation checks.
- `risk_scorer.py`: Calculates severity-based risk scores.
- `analyzer.py`: Coordinates policy detection and risk assessment.
- `database.py`: Stores audit metadata in SQLite.
- `app.py`: Exposes dashboard and REST API routes.

SHA-256 transcript hashes are stored instead of raw transcript text. SQL queries use parameterized statements.

## 5. Invariants, Concurrency & Edge Conditions

Automated tests cover empty and invalid inputs, policy detection, negated statements, risk-score boundaries, and application-level validation.

The application validates transcript types and constrains history retrieval limits. Risk scores remain between 0 and 100.

SQLite provides persistent local audit storage. Production-grade concurrent-write behavior and distributed deployment have not yet been load-tested.

## 6. Empirical Benchmarks & Performance Metrics

The automated test suite currently passes **27 tests**.

An in-process benchmark executed 10,000 analyses:

- Total execution time: 0.3403 seconds
- Average analysis time: 0.0340 ms
- Throughput: 29,389.08 analyses per second

The benchmark measures policy and risk analysis only. It excludes database operations, HTTP requests, speech recognition and concurrent workloads. These results are not a production-scale capacity claim.

## 7. Trade-Off Analysis & Scalability Limits

The rule-based approach is lightweight, deterministic and easy to inspect. However, regular expressions and keyword-based negation checks cannot understand every contextual or adversarial variation.

The current implementation is a prototype. Scaling to 100,000 daily calls would require further semantic validation, concurrency testing, production deployment infrastructure and performance evaluation.

## 8. AI Assistance Audit Log

ChatGPT was used for implementation guidance, debugging assistance, test-case development, documentation and explanations of software engineering concepts.

During development, an implementation/test-file placement mistake caused test failures. The issue was diagnosed by inspecting the project files, separating test cases from application logic, and rerunning the test suite. The corrected implementation passed all 27 tests.

All final code and test results were checked locally by the candidate.
