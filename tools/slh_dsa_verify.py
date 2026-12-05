#!/usr/bin/env python3
"""Independent SLH-DSA (FIPS 205) verifier for the SHA-2 instantiation, with arbitrary parameters.

Written from FIPS 205 (Algorithms 4, 5, 8, 9, 11, 12, 13, 17, 19, 24) for PROJECT486 Quantum Shield's
evaluation of Ethereum post-quantum signature repositories. Standard library only (hashlib, hmac).

It is validated against NIST ACVP SLH-DSA sigVer vectors for every SHA-2 parameter set
(see check_acvp.py) before being used on non-standard parameter sets such as the
NIST SP 800-230 (initial public draft) set SLH-DSA-SHA2-128-24.

Verification only. Not constant-time (verification uses public data only).
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass


@dataclass(frozen=True)
class Params:
    name: str
    n: int
    h: int
    d: int
    hp: int  # h' = h / d
    a: int
    k: int
    lgw: int

    @property
    def w(self) -> int:
        return 1 << self.lgw

    @property
    def len1(self) -> int:
        return (8 * self.n + self.lgw - 1) // self.lgw

    @property
    def len2(self) -> int:
        # FIPS 205 eq. (5.3): floor(log2(len1 * (w - 1)) / lg_w) + 1
        x, bits = self.len1 * (self.w - 1), 0
        while (1 << (bits + 1)) <= x:
            bits += 1
        return bits // self.lgw + 1

    @property
    def wots_len(self) -> int:
        return self.len1 + self.len2

    @property
    def m(self) -> int:
        return -(-(self.k * self.a) // 8) + -(-(self.h - self.hp) // 8) + -(-self.hp // 8)

    @property
    def sig_bytes(self) -> int:
        return self.n * (1 + self.k * (1 + self.a) + self.h + self.d * self.wots_len)


# FIPS 205 Table 2 (SHA-2 sets) + NIST SP 800-230 ipd SLH-DSA-SHA2-128-24 (n=16, h=22, d=1, a=24, k=6, w=4)
PARAMS = {
    "SLH-DSA-SHA2-128s": Params("SLH-DSA-SHA2-128s", 16, 63, 7, 9, 12, 14, 4),
    "SLH-DSA-SHA2-128f": Params("SLH-DSA-SHA2-128f", 16, 66, 22, 3, 6, 33, 4),
    "SLH-DSA-SHA2-192s": Params("SLH-DSA-SHA2-192s", 24, 63, 7, 9, 14, 17, 4),
    "SLH-DSA-SHA2-192f": Params("SLH-DSA-SHA2-192f", 24, 66, 22, 3, 8, 33, 4),
    "SLH-DSA-SHA2-256s": Params("SLH-DSA-SHA2-256s", 32, 64, 8, 8, 14, 22, 4),
    "SLH-DSA-SHA2-256f": Params("SLH-DSA-SHA2-256f", 32, 68, 17, 4, 9, 35, 4),
    "SLH-DSA-SHA2-128-24": Params("SLH-DSA-SHA2-128-24", 16, 22, 1, 22, 24, 6, 2),
}

WOTS_HASH, WOTS_PK, TREE, FORS_TREE, FORS_ROOTS = 0, 1, 2, 3, 4


class ADRS:
    __slots__ = ("b",)

    def __init__(self, b: bytes | None = None):
        self.b = bytearray(b if b is not None else 32)

    def copy(self) -> "ADRS":
        return ADRS(bytes(self.b))

    def _set(self, off: int, ln: int, v: int):
        self.b[off : off + ln] = v.to_bytes(ln, "big")

    def set_layer(self, v):
        self._set(0, 4, v)

    def set_tree(self, v):
        self._set(4, 12, v)

    def set_type_and_clear(self, t):
        self._set(16, 4, t)
        self.b[20:32] = bytes(12)

    def set_keypair(self, v):
        self._set(20, 4, v)

    def keypair(self) -> int:
        return int.from_bytes(self.b[20:24], "big")

    def set_chain(self, v):  # also tree height
        self._set(24, 4, v)

    set_tree_height = set_chain

    def set_hash(self, v):  # also tree index
        self._set(28, 4, v)

    set_tree_index = set_hash

    def tree_index(self) -> int:
        return int.from_bytes(self.b[28:32], "big")

    def compressed(self) -> bytes:
        # FIPS 205 §11.2: ADRSc = ADRS[3] || ADRS[8:16] || ADRS[19] || ADRS[20:32]  (22 bytes)
        b = self.b
        return bytes(b[3:4]) + bytes(b[8:16]) + bytes(b[19:20]) + bytes(b[20:32])


def base_2b(x: bytes, b: int, out_len: int) -> list[int]:
    out, i, bits, total = [], 0, 0, 0
    for _ in range(out_len):
        while bits < b:
            total = (total << 8) + x[i]
            i += 1
            bits += 8
        bits -= b
        out.append((total >> bits) & ((1 << b) - 1))
    return out


def mgf1(seed: bytes, length: int, h) -> bytes:
    out, c = b"", 0
    while len(out) < length:
        out += h(seed + c.to_bytes(4, "big")).digest()
        c += 1
    return out[:length]


class SHA2Hashes:
    """FIPS 205 §11.2.1 (category 1, n=16) and §11.2.2 (categories 3, 5)."""

    def __init__(self, p: Params, pk_seed: bytes):
        self.p, self.seed = p, pk_seed
        self.big = p.n > 16
        self.pad64 = pk_seed + bytes(64 - p.n)
        self.pad128 = pk_seed + bytes(128 - p.n)

    def h_msg(self, r: bytes, pk_root: bytes, msg: bytes) -> bytes:
        hh = hashlib.sha512 if self.big else hashlib.sha256
        return mgf1(r + self.seed + hh(r + self.seed + pk_root + msg).digest(), self.p.m, hh)

    def F(self, adrs: ADRS, m1: bytes) -> bytes:
        return hashlib.sha256(self.pad64 + adrs.compressed() + m1).digest()[: self.p.n]

    def H(self, adrs: ADRS, m2: bytes) -> bytes:
        if self.big:
            return hashlib.sha512(self.pad128 + adrs.compressed() + m2).digest()[: self.p.n]
        return hashlib.sha256(self.pad64 + adrs.compressed() + m2).digest()[: self.p.n]

    T = H


def chain(hs: SHA2Hashes, x: bytes, i: int, s: int, adrs: ADRS) -> bytes:
    for j in range(i, i + s):
        adrs.set_hash(j)
        x = hs.F(adrs, x)
    return x


def wots_pk_from_sig(hs: SHA2Hashes, sig: bytes, msg: bytes, adrs: ADRS) -> bytes:
    p = hs.p
    n, w, lgw = p.n, p.w, p.lgw
    m = base_2b(msg, lgw, p.len1)
    csum = sum(w - 1 - x for x in m)
    csum <<= (8 - ((p.len2 * lgw) % 8)) % 8
    m += base_2b(csum.to_bytes(-(-(p.len2 * lgw) // 8), "big"), lgw, p.len2)
    tmp = b""
    for i in range(p.wots_len):
        adrs.set_chain(i)
        tmp += chain(hs, sig[i * n : (i + 1) * n], m[i], w - 1 - m[i], adrs)
    pk_adrs = adrs.copy()
    pk_adrs.set_type_and_clear(WOTS_PK)
    pk_adrs.set_keypair(adrs.keypair())
    return hs.T(pk_adrs, tmp)


def xmss_pk_from_sig(hs: SHA2Hashes, idx: int, sig_xmss: bytes, msg: bytes, adrs: ADRS) -> bytes:
    p = hs.p
    n = p.n
    adrs.set_type_and_clear(WOTS_HASH)
    adrs.set_keypair(idx)
    wsig, auth = sig_xmss[: p.wots_len * n], sig_xmss[p.wots_len * n :]
    node = wots_pk_from_sig(hs, wsig, msg, adrs)
    adrs.set_type_and_clear(TREE)
    adrs.set_tree_index(idx)
    for k in range(p.hp):
        adrs.set_tree_height(k + 1)
        a_k = auth[k * n : (k + 1) * n]
        if (idx >> k) & 1 == 0:
            adrs.set_tree_index(adrs.tree_index() // 2)
            node = hs.H(adrs, node + a_k)
        else:
            adrs.set_tree_index((adrs.tree_index() - 1) // 2)
            node = hs.H(adrs, a_k + node)
    return node


def ht_verify(hs: SHA2Hashes, msg: bytes, sig_ht: bytes, idx_tree: int, idx_leaf: int, pk_root: bytes) -> bool:
    p = hs.p
    xl = (p.wots_len + p.hp) * p.n
    adrs = ADRS()
    adrs.set_tree(idx_tree)
    node = xmss_pk_from_sig(hs, idx_leaf, sig_ht[0:xl], msg, adrs)
    for j in range(1, p.d):
        idx_leaf = idx_tree & ((1 << p.hp) - 1)
        idx_tree >>= p.hp
        adrs.set_layer(j)
        adrs.set_tree(idx_tree)
        node = xmss_pk_from_sig(hs, idx_leaf, sig_ht[j * xl : (j + 1) * xl], node, adrs)
    return node == pk_root


def fors_pk_from_sig(hs: SHA2Hashes, sig_fors: bytes, md: bytes, adrs: ADRS) -> bytes:
    p = hs.p
    n, a, k = p.n, p.a, p.k
    indices = base_2b(md, a, k)
    roots = b""
    for i in range(k):
        base = i * (a + 1) * n
        sk = sig_fors[base : base + n]
        adrs.set_tree_height(0)
        adrs.set_tree_index((i << a) + indices[i])
        node = hs.F(adrs, sk)
        for j in range(a):
            auth_j = sig_fors[base + (j + 1) * n : base + (j + 2) * n]
            adrs.set_tree_height(j + 1)
            if (indices[i] >> j) & 1 == 0:
                adrs.set_tree_index(adrs.tree_index() // 2)
                node = hs.H(adrs, node + auth_j)
            else:
                adrs.set_tree_index((adrs.tree_index() - 1) // 2)
                node = hs.H(adrs, auth_j + node)
        roots += node
    pk_adrs = adrs.copy()
    pk_adrs.set_type_and_clear(FORS_ROOTS)
    pk_adrs.set_keypair(adrs.keypair())
    return hs.T(pk_adrs, roots)


def verify_internal(p: Params, msg: bytes, sig: bytes, pk: bytes) -> bool:
    """FIPS 205 Algorithm 20 (slh_verify_internal)."""
    n = p.n
    if len(sig) != p.sig_bytes or len(pk) != 2 * n:
        return False
    pk_seed, pk_root = pk[:n], pk[n:]
    hs = SHA2Hashes(p, pk_seed)
    r = sig[:n]
    fors_len = p.k * (1 + p.a) * n
    sig_fors, sig_ht = sig[n : n + fors_len], sig[n + fors_len :]
    digest = hs.h_msg(r, pk_root, msg)
    ka = -(-(p.k * p.a) // 8)
    tl = -(-(p.h - p.hp) // 8)
    ll = -(-p.hp // 8)
    md = digest[:ka]
    idx_tree = int.from_bytes(digest[ka : ka + tl], "big") & ((1 << (p.h - p.hp)) - 1) if tl else 0
    idx_leaf = int.from_bytes(digest[ka + tl : ka + tl + ll], "big") & ((1 << p.hp) - 1)
    adrs = ADRS()
    adrs.set_tree(idx_tree)
    adrs.set_type_and_clear(FORS_TREE)
    adrs.set_keypair(idx_leaf)
    pk_fors = fors_pk_from_sig(hs, sig_fors, md, adrs)
    return ht_verify(hs, pk_fors, sig_ht, idx_tree, idx_leaf, pk_root)


def verify_pure(p: Params, msg: bytes, sig: bytes, pk: bytes, ctx: bytes = b"") -> bool:
    """FIPS 205 Algorithm 24 (slh_verify, pure / external interface)."""
    if len(ctx) > 255:
        return False
    return verify_internal(p, b"\x00" + bytes([len(ctx)]) + ctx + msg, sig, pk)
