# Quantum Shield report — leanEthereum_sig.golf-dev

Generated 2026-12-04T18:41:24.361Z by PROJECT486 Quantum Shield 0.2.0. Policy: NIST PQC transition (default).

**Grade A (92/100)** — 2 issue(s): 0 automatic, 0 assisted, 2 manual.

> Data that must stay secret for 10 years, plus 3 years to migrate, needs protection until about 2039. NIST plans to deprecate quantum-vulnerable public-key algorithms after 2030 and disallow them after 2035 (NIST IR 8547, initial public draft). Traffic recorded today could still be sensitive when quantum attacks become possible, so key exchange is rated high.

| Severity | Issue | Where | Fix |
|---|---|---|---|
| medium | SHA-1 hashing (hashlib) | service/seed_demo.py:104 | Manual change |
| low | SHA-1 hashing (hashlib) — test code | service/tests/test_record_snapshot.py:20 | Manual change |

## [MEDIUM] SHA-1 hashing (hashlib)

Location: `service/seed_demo.py:104`

SHA-1 is already unsafe today: Practical collisions (SHAttered, 2017); unsafe for signatures. (fine only for non-security uses such as cache keys)

**What to do:** SHA-256 / SHA-384

## [LOW] SHA-1 hashing (hashlib) — test code

Location: `service/tests/test_record_snapshot.py:20`

SHA-1 is already unsafe today: Practical collisions (SHAttered, 2017); unsafe for signatures. (fine only for non-security uses such as cache keys) (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** SHA-256 / SHA-384

---
Score formula: 100 − Σ per rule: weight × (1 + 0.25 × extra occurrences, max 8); weights critical 35, high 15, medium 6, low 2, info 0. A ≥ 90, B ≥ 75, C ≥ 60, D ≥ 40, F < 40.

Post-quantum readiness is not a guarantee of security against all future attacks.