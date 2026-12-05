#!/usr/bin/env python3
"""Verify the SPHINCs- repo's pinned SLH-DSA-SHA2-128-24 KAT (signers/slhvk-sha2-128-24/kat-counter0.json)
with the independent verifier, plus negative checks (every single-byte change of the signature, every
single-bit flip of the message envelope and public key must be rejected)."""
import hashlib, json, sys, time
from slh_dsa_verify import PARAMS, verify_internal

kat = json.load(open(sys.argv[1]))
p = PARAMS["SLH-DSA-SHA2-128-24"]
n = p.n
pk = bytes.fromhex(kat["public_key"]["pkSeed"][2:])[:n] + bytes.fromhex(kat["public_key"]["pkRoot"][2:])[:n]
sig = bytes.fromhex(kat["signature"][2:])
env = bytes.fromhex(kat["inputs"]["message_envelope"][2:])
M = bytes.fromhex(kat["inputs"]["message_M"][2:])
assert env == b"\x00\x00" + M, "envelope is not FIPS 205 external pure with empty context"
assert len(sig) == p.sig_bytes == kat["signature_len"], (len(sig), p.sig_bytes)
assert hashlib.sha256(sig).hexdigest() == kat["signature_sha256"].removeprefix("0x"), "signature_sha256 mismatch"
ok = verify_internal(p, env, sig, pk)
print(f"pinned KAT verifies with independent implementation: {ok}")
t0 = time.time()
acc = 0
for i in range(len(sig)):
    s2 = bytearray(sig); s2[i] ^= 0x01
    acc += verify_internal(p, env, bytes(s2), pk)
print(f"signature: {len(sig)} single-bit flips (bit 0 of every byte), accepted: {acc}")
acc = sum(verify_internal(p, bytes(e), sig, pk) for e in (bytearray(env[:i // 8]) + bytes([env[i // 8] ^ (1 << (i % 8))]) + env[i // 8 + 1:] for i in range(len(env) * 8)))
print(f"message envelope: {len(env) * 8} bit flips, accepted: {acc}")
acc = sum(verify_internal(p, env, sig, pk[:i // 8] + bytes([pk[i // 8] ^ (1 << (i % 8))]) + pk[i // 8 + 1:]) for i in range(len(pk) * 8))
print(f"public key: {len(pk) * 8} bit flips, accepted: {acc}")
print(f"wrong length: {verify_internal(p, env, sig[:-1], pk)} / {verify_internal(p, env, sig + b'\\0', pk)}  ({time.time() - t0:.1f}s)")
