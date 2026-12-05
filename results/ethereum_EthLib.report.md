# Quantum Shield report — ethereum_EthLib

Generated 2026-12-04T18:41:48.023Z by PROJECT486 Quantum Shield 0.2.0. Policy: NIST PQC transition (default).

**Grade B (80/100)** — 52 issue(s): 0 automatic, 0 assisted, 52 manual.

> Data that must stay secret for 10 years, plus 3 years to migrate, needs protection until about 2039. NIST plans to deprecate quantum-vulnerable public-key algorithms after 2030 and disallow them after 2035 (NIST IR 8547, initial public draft). Traffic recorded today could still be sensitive when quantum attacks become possible, so key exchange is rated high.

| Severity | Issue | Where | Fix |
|---|---|---|---|
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/bls/fixtures.py:4 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/bls/test_draft_operations.py:5 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/bls/test_draft_operations.py:8 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/bls/test_eth_aggregate_pubkeys.py:6 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/bls/test_eth_fast_aggregate_verify.py:6 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/bls/test_key_gen.py:4 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/bls/test_key_gen.py:6 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/bls/test_pairing.py:6 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/bls/test_pinned_vectors.py:12 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/bls/test_wycheproof.py:10 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/consensus/ssz_bytes.py:7 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/consensus/test_builder_api.py:11 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/consensus/test_builder_bids_gloas.py:10 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/consensus/test_honest_aggregation.py:7 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/consensus/test_honest_proposer.py:8 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/consensus/test_honest_validator.py:7 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/consensus/test_remote_signing_api.py:12 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/consensus/test_weak_subjectivity.py:7 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/errors/test_errors.py:10 | Manual change |
| low | ECDSA signatures (P-256 module import) — test code | bindings/python/tests/errors/test_errors.py:10 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/errors/test_errors.py:10 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/errors/test_errors.py:10 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code | bindings/python/tests/kzg/fixtures.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/fixtures.py:8 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_blob_to_kzg_commitment.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_compute_blob_kzg_proof.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_compute_cells_and_kzg_proofs.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_compute_cells.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_compute_challenge.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_compute_kzg_proof.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_compute_verify_cell_kzg_proof_batch_challenge.py:4 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_recover_cells_and_kzg_proofs.py:8 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_rejections.py:2 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/kzg/test_trusted_setup.py:12 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_trusted_setup.py:12 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_verify_blob_kzg_proof_batch.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_verify_blob_kzg_proof.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_verify_cell_kzg_proof_batch.py:6 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/kzg/test_verify_kzg_proof.py:6 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/noise/test_noise.py:10 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/secp256k1/test_address.py:7 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/secp256k1/test_address.py:10 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/secp256k1/test_ecdh.py:8 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/secp256k1/test_encoding.py:4 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/secp256k1/test_recover.py:6 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/secp256k1/test_rejects.py:8 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/secp256k1/test_sign.py:9 | Manual change |
| low | ECDSA secp256k1 signatures (secp256k1 module import) — test code | bindings/python/tests/secp256k1/test_verify.py:6 | Manual change |
| low | ECDSA signatures (P-256 module import) — test code | bindings/python/tests/secp256r1/test_verify.py:9 | Manual change |
| low | BLS signatures (BLS12-381) signatures (BLS module import) — test code | bindings/python/tests/threads/test_threads.py:9 | Manual change |
| low | KZG polynomial commitments in use (KZG commitments) — test code | bindings/python/tests/transactions/test_network.py:9 | Manual change |
| low | BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) | scripts/test_check_fixture_pins.py:497 | Manual change |

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/bls/fixtures.py:4`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/bls/test_draft_operations.py:5`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/bls/test_draft_operations.py:8`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/bls/test_eth_aggregate_pubkeys.py:6`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/bls/test_eth_fast_aggregate_verify.py:6`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/bls/test_key_gen.py:4`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/bls/test_key_gen.py:6`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/bls/test_pairing.py:6`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/bls/test_pinned_vectors.py:12`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/bls/test_wycheproof.py:10`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/consensus/ssz_bytes.py:7`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/consensus/test_builder_api.py:11`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/consensus/test_builder_bids_gloas.py:10`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/consensus/test_honest_aggregation.py:7`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/consensus/test_honest_proposer.py:8`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/consensus/test_honest_validator.py:7`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/consensus/test_remote_signing_api.py:12`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/consensus/test_weak_subjectivity.py:7`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/errors/test_errors.py:10`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] ECDSA signatures (P-256 module import) — test code

Location: `bindings/python/tests/errors/test_errors.py:10`

ECDSA is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/errors/test_errors.py:10`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/errors/test_errors.py:10`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS) — test code

Location: `bindings/python/tests/kzg/fixtures.py:6`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/fixtures.py:8`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_blob_to_kzg_commitment.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_compute_blob_kzg_proof.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_compute_cells_and_kzg_proofs.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_compute_cells.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_compute_challenge.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_compute_kzg_proof.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_compute_verify_cell_kzg_proof_batch_challenge.py:4`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_recover_cells_and_kzg_proofs.py:8`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_rejections.py:2`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/kzg/test_trusted_setup.py:12`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_trusted_setup.py:12`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_verify_blob_kzg_proof_batch.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_verify_blob_kzg_proof.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_verify_cell_kzg_proof_batch.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/kzg/test_verify_kzg_proof.py:6`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/noise/test_noise.py:10`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/secp256k1/test_address.py:7`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/secp256k1/test_address.py:10`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/secp256k1/test_ecdh.py:8`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/secp256k1/test_encoding.py:4`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/secp256k1/test_recover.py:6`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/secp256k1/test_rejects.py:8`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/secp256k1/test_sign.py:9`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA secp256k1 signatures (secp256k1 module import) — test code

Location: `bindings/python/tests/secp256k1/test_verify.py:6`

ECDSA secp256k1 is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] ECDSA signatures (P-256 module import) — test code

Location: `bindings/python/tests/secp256r1/test_verify.py:9`

ECDSA is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required

## [LOW] BLS signatures (BLS12-381) signatures (BLS module import) — test code

Location: `bindings/python/tests/threads/test_threads.py:9`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

## [LOW] KZG polynomial commitments in use (KZG commitments) — test code

Location: `bindings/python/tests/transactions/test_network.py:9`

KZG polynomial commitments are in use. Pairing-based commitments (e.g. EIP-4844 blobs); binding relies on discrete-log assumptions that Shor's algorithm breaks. (Found in test or example code, so it is rated low; confirm it is not used in production.)

**What to do:** Hash-based commitments (FRI / STARK-style)

## [LOW] BLS signatures (BLS12-381) signatures (py_ecc / blst BLS)

Location: `scripts/test_check_fixture_pins.py:497`

BLS signatures (BLS12-381) is used for signatures. A future quantum computer could forge these signatures or recover the private key.

**What to do:** ML-DSA (FIPS 204) or SLH-DSA (FIPS 205); keep classical signatures only where a hybrid/composite transition is required; Ethereum post-quantum research focuses on hash-based signatures with SNARK/STARK aggregation

---
Score formula: 100 − Σ per rule: weight × (1 + 0.25 × extra occurrences, max 8); weights critical 35, high 15, medium 6, low 2, info 0. A ≥ 90, B ≥ 75, C ≥ 60, D ≥ 40, F < 40.

Post-quantum readiness is not a guarantee of security against all future attacks.