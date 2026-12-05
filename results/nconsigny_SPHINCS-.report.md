# Quantum Shield report — nconsigny_SPHINCS-

Generated 2026-12-04T18:42:07.857Z by PROJECT486 Quantum Shield 0.2.0. Policy: NIST PQC transition (default).

**Grade A (96/100)** — 6 issue(s): 0 automatic, 0 assisted, 6 manual.

> Data that must stay secret for 10 years, plus 3 years to migrate, needs protection until about 2039. NIST plans to deprecate quantum-vulnerable public-key algorithms after 2030 and disallow them after 2035 (NIST IR 8547, initial public draft). Traffic recorded today could still be sensitive when quantum attacks become possible, so key exchange is rated high.

| Severity | Issue | Where | Fix |
|---|---|---|---|
| low | ECDSA secp256k1 signatures (eth_account) | legacy/script/send_userop.py:213 | Manual change |
| low | ECDSA secp256k1 signatures (eth_account) | legacy/script/send_userop.py:237 | Manual change |
| low | ECDSA secp256k1 signatures (eth_account) | script/deploy_safe_pq_ethrex.py:99 | Manual change |
| low | ECDSA secp256k1 signatures (eth_account) | script/send_userop_c13.py:174 | Manual change |
| low | ECDSA secp256k1 signatures (RustCrypto ECDSA) | signers/signer-wasm/src/keygen.rs:16 | Manual change |
| low | ECDSA secp256k1 signatures (OpenZeppelin ECDSA.recover) | src/SphincsAccount.sol:156 | Manual change |
| info | Post-quantum capable library: @noble/post-quantum | signers/noble-slh-dsa/package.json:12 | Manual change |

## [LOW] ECDSA secp256k1 signatures (eth_account)

Location: `legacy/script/send_userop.py:213`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key.

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (eth_account)

Location: `legacy/script/send_userop.py:237`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key.

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (eth_account)

Location: `script/deploy_safe_pq_ethrex.py:99`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key.

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (eth_account)

Location: `script/send_userop_c13.py:174`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key.

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (RustCrypto ECDSA)

Location: `signers/signer-wasm/src/keygen.rs:16`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key.

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (OpenZeppelin ECDSA.recover)

Location: `src/SphincsAccount.sol:156`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key.

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

---
Score formula: 100 − Σ per rule: weight × (1 + 0.25 × extra occurrences, max 8); weights critical 35, high 15, medium 6, low 2, info 0. A ≥ 90, B ≥ 75, C ≥ 60, D ≥ 40, F < 40.

Post-quantum readiness is not a guarantee of security against all future attacks.