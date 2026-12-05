# Quantum Shield evaluation of Ethereum post-quantum signature repositories

PROJECT486 Labs · 2026-12-04 · Quantum Shield 0.2.1 · Technical note on Quantum Shield: [doi:10.5281/zenodo.24811691](https://doi.org/10.5281/zenodo.24811691)

We ran PROJECT486 Quantum Shield and an independent SLH-DSA verifier against five public repositories in Ethereum's post-quantum signature work. Every number below comes from the commands in [Reproduce](#reproduce).

The scope is limited:

- This is not an audit.
- We do not claim any integration with Ethereum.
- We did not modify any of the evaluated projects; the patches were applied only in a throw-away copy.

## Scope (pinned commits)

| Repository | Commit | Contents |
|---|---|---|
| [nconsigny/SPHINCS-](https://github.com/nconsigny/SPHINCS-) | `61b63f1aa07c630747db080f65fc5f9e23141d2d` | EVM verifiers for SLH-DSA variants; hybrid ECDSA + SPHINCS+ account |
| [vbuterin/sphincsminus](https://github.com/vbuterin/sphincsminus) | `6fe2648e457c88d343c1d63551e42eb79c28be3b` | SPHINCS- reference (Python + Lean) |
| [leanEthereum/leanVM](https://github.com/leanEthereum/leanVM) | `de5d74a5ae9ce2390113fb0f6f83281fd357b3bb` | Hash-based zkVM |
| [leanEthereum/sig.golf-dev](https://github.com/leanEthereum/sig.golf-dev) | `7baf855c00d3cde49e743acfa342266f7d4a9afd` | Hash-based signature competition (Lean proofs + service) |
| [ethereum/EthLib](https://github.com/ethereum/EthLib) | `1e473cd298d0889d1225da65059006170f8ab294` | Formally verified Ethereum primitives (Lean) + bindings |

## Summary

1. **SLH-DSA-SHA2-128-24 EVM verifier (nconsigny/SPHINCS-, `src/sha/`).**
   - We wrote an independent FIPS 205 SHA-2 verifier in Python, using the standard library only. It agrees with all **168/168** NIST ACVP SLH-DSA sigVer vectors for the six SHA-2 parameter sets (internal and external/pure interfaces), including the negative cases.
   - That verifier accepts the repository's pinned SP 800-230 (ipd) KAT. It rejects all **4,384** single-bit mutations we tried: 3,856 to the signature, 272 to the message envelope and 256 to the public key.
   - On the EVM, the repository's own KAT suites pass (4/4). Our Foundry mutation suite passes 9/9: the same signature and message mutations are all rejected, all 256 non-canonical public-key encodings revert, and wrong signature lengths are rejected.
   - The two implementations agree on every case we tried.
2. **vbuterin/sphincsminus: possible hash-function mismatch in the documentation.**
   - The README describes the hash as "KECCAK256-compatible SHA3-256". Both the Python reference (`hashlib.sha3_256`) and the Lean implementation (`SHA3.lean`, padding `0x06 ‖ 10*1`) implement **FIPS 202 SHA3-256**.
   - SHA3-256 is not Ethereum's `keccak256`, which uses the original Keccak padding `0x01`. For example, `sha3_256("")` is `a7ffc6f8…`, while `keccak256("")` is `c5d24601…`.
   - Signatures from this reference would therefore not verify with an EVM verifier built on the `KECCAK256` opcode, unless that verifier implements SHA3-256 padding. We suggest clarifying which function is intended.
   - The repository's own test vector verifies and `python sphincs_minus.py test` passes. The only test vector uses toy parameters (n=16, h=4, d=2, a=3, k=3).
3. **Classical cryptography inventory (Quantum Shield 0.2, CycloneDX 1.6 CBOMs in [`results/`](results)).**
   - **EthLib**: its Python bindings and tests expose the quantum-vulnerable primitives that Ethereum uses today: secp256k1 ECDSA, P-256, BLS12-381 signatures and KZG commitments. This is the expected set; the CBOM gives the migration map in machine-readable form.
   - **SPHINCS-**: the hybrid account requires **both** an ECDSA and a SPHINCS+ signature (`SphincsAccount._validateSignature`), so breaking ECDSA alone does not authorize a UserOp. ECDSA still identifies the account and remains quantum-exposed by design. ECDSA also appears in deployment scripts (`eth_account`) and in the WASM signer, where it is used for address derivation only.
   - **sig.golf-dev**: SHA-1 is used to make deterministic demo commit identifiers. This is not a security use.
   - **leanVM** and **sphincsminus**: no classical public-key cryptography in the scanned languages.
4. **Coverage limits.** Quantum Shield scans source in 11 languages; Solidity was added for this evaluation. It does not analyse Lean, which is most of leanVM, sig.golf and EthLib. A "no findings" result for those repositories means nothing was found in the scanned files, not that the project was proven free of classical cryptography.

## Changes to Quantum Shield made during this evaluation

The first scan missed Ethereum-specific usage, so we added the following detection rules (released in Quantum Shield 0.2.1):

- **Solidity:**
  - `ecrecover`
  - OpenZeppelin `ECDSA.recover` / `tryRecover` / `*Calldata`
  - `SignatureChecker.isValidSignatureNow`
  - P-256 `P256.verify*` (RIP-7212)
- **Python:**
  - `eth_account`
  - `eth_keys` / `coincurve`
  - `py_ecc` / `blst` BLS
  - crypto-module imports of `secp256k1`, `secp256r1`, `bls` and `kzg`
  - `ckzg`
- **JavaScript / TypeScript:**
  - ethers `Wallet`
  - viem local accounts
  - `@noble/curves` `bls12_381`
- **Rust:**
  - `blst`
  - alloy / ethers-rs local signers
- **Go:** go-ethereum `crypto.*`
- **Catalog:** new entries `BLS12-381` (signature) and `KZG` (commitment), both marked quantum-vulnerable.

## Details

### SLH-DSA-SHA2-128-24 (NIST SP 800-230 ipd parameters: n=16, h=22, d=1, a=24, k=6, w=4)

| Check | Result |
|---|---|
| `tools/check_acvp.py` (independent verifier vs NIST ACVP SLH-DSA sigVer, SHA-2 sets, internal + external/pure) | 168 agree, 0 disagree |
| Signature length for the set (computed) vs fixture `signature_len` | 3856 = 3856 |
| Fixture `signature_sha256` | matches |
| Message envelope | `0x00 ‖ 0x00 ‖ M` (FIPS 205 external, empty context) |
| Independent verifier on the pinned KAT | **valid** |
| Signature, bit 0 of each of 3,856 bytes flipped (Python / EVM) | 0 accepted / 0 accepted |
| Message envelope, 272 single-bit flips (Python) · message `M`, 256 flips (EVM) | 0 accepted / 0 accepted |
| Public key, 256 bit flips (Python) · top 16 bytes of pkSeed and pkRoot, 256 flips (EVM) | 0 accepted / 0 accepted |
| Low 16 bytes of pkSeed and pkRoot (non-canonical encodings), 256 flips (EVM) | 256 revert with `Invalid public key` |
| Signature 1 byte short or long | rejected (Python and EVM) |
| Repository KAT suites (`SLH-DSA-SHA2-128-24-KAT`, `-JsonKAT`) | 4/4 pass |

Limits:

- The repository pins **one** KAT vector for this set, and NIST does not publish ACVP vectors for the SP 800-230 draft parameter sets.
- Mutation testing shows the verifier rejects modified inputs. It does not replace multiple independent known-answer vectors.
- A natural next step is to generate many vectors with an independent signer and compare them across implementations.

### Quantum Shield scan results

| Repository | Files scanned | Grade | Findings (in test code) | CBOM components |
|---|---|---|---|---|
| nconsigny/SPHINCS- (without submodules) | 403 | A 96 | 6 + 1 info | secp256k1 ECDSA, @noble/post-quantum, k256 |
| vbuterin/sphincsminus | 16 | A 100 | 0 | 0 |
| leanEthereum/leanVM | 3,568 | A 100 | 0 | 0 |
| leanEthereum/sig.golf-dev | 174 | A 92 | 2 (1) | SHA-1 |
| ethereum/EthLib | 26,104 of 42,213 (rest skipped as data or unsupported) | B 80 | 52 (51) | BLS12-381, secp256k1, P-256 ECDSA, KZG |

The grades come from Quantum Shield's generic risk model, which is designed for application code. For Ethereum protocol libraries they are an inventory signal, not a quality judgement.

## Reproduce

```bash
# repositories at the pinned commits (see table)
git clone https://github.com/nconsigny/SPHINCS- && git -C SPHINCS- checkout 61b63f1aa07c630747db080f65fc5f9e23141d2d
# ... same for the others

# 1. independent SLH-DSA verifier vs NIST ACVP (usnistgov/ACVP-Server @ c719d09b,
#    gen-val/json-files/SLH-DSA-sigVer-FIPS205/internalProjection.json, sha256 fc63f098…c092d0)
python3 tools/check_acvp.py internalProjection.json

# 2. the pinned SLH-DSA-SHA2-128-24 KAT + negative checks
python3 tools/check_kat_128_24.py SPHINCS-/signers/slhvk-sha2-128-24/kat-counter0.json

# 3. EVM verifier: the repo's KATs + our mutation suite (Foundry 1.10.1, solc 0.8.33, ffi disabled)
cp foundry/QS_SLH_DSA_SHA2_128_24_Mutation.t.sol SPHINCS-/test/
cd SPHINCS- && git submodule update --init lib/forge-std lib/openzeppelin-contracts lib/account-abstraction
#  compatibility edits in a throw-away copy only:
#  - Foundry 1.10 rejects the bare `version = "0.7.6"` in compilation_restrictions (use "=0.7.6" or drop it)
#  - test/safe/ (Safe 0.7.6 imports) moved out of the tree
FOUNDRY_FFI=false forge test --match-path 'test/SLH-DSA-SHA2-128-24-*KAT.t.sol'
FOUNDRY_FFI=false forge test --match-path 'test/QS_SLH_DSA_SHA2_128_24_Mutation.t.sol' -vv

# 4. inventory + CBOM (Quantum Shield CLI, https://project486.org/shield/developers)
node quantum-shield.mjs scan code SPHINCS- --json --no-save > SPHINCS-.report.json
node quantum-shield.mjs cbom SPHINCS- --out SPHINCS-.cbom.cdx.json
```

## Files

- `tools/slh_dsa_verify.py`: independent FIPS 205 SHA-2 verifier with arbitrary parameters, standard library only.
- `tools/check_acvp.py`: validation against NIST ACVP.
- `tools/check_kat_128_24.py`: KAT and mutation checks for SLH-DSA-SHA2-128-24.
- `foundry/QS_SLH_DSA_SHA2_128_24_Mutation.t.sol`: the EVM mutation suite.
- `results/`: Quantum Shield reports (JSON, Markdown) and CycloneDX 1.6 CBOMs per repository.

Contact: ben@project486.org · https://project486.org/shield · License: Apache-2.0
