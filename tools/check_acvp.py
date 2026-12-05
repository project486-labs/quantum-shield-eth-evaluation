#!/usr/bin/env python3
"""Validate slh_dsa_verify.py against NIST ACVP SLH-DSA sigVer vectors (SHA-2 sets, internal + external/pure).

Usage: python3 check_acvp.py <ACVP-Server>/gen-val/json-files/SLH-DSA-sigVer-FIPS205/internalProjection.json
"""
import json
import sys
import time

from slh_dsa_verify import PARAMS, verify_internal, verify_pure

d = json.load(open(sys.argv[1]))
ok = bad = skipped = 0
t0 = time.time()
for g in d["testGroups"]:
    ps = g["parameterSet"]
    iface, pre = g["signatureInterface"], g.get("preHash")
    if ps not in PARAMS or pre == "preHash":
        skipped += len(g["tests"])
        continue
    p = PARAMS[ps]
    for t in g["tests"]:
        msg, sig, pk = (bytes.fromhex(t[k]) for k in ("message", "signature", "pk"))
        if iface == "internal":
            got = verify_internal(p, msg, sig, pk)
        else:
            got = verify_pure(p, msg, sig, pk, bytes.fromhex(t.get("context", "")))
        if got == t["testPassed"]:
            ok += 1
        else:
            bad += 1
            print(f"MISMATCH tg={g['tgId']} tc={t['tcId']} {ps} {iface} expected={t['testPassed']} got={got} reason={t.get('reason')}")
print(f"ACVP SLH-DSA sigVer (SHA-2, internal + external/pure): {ok} agree, {bad} disagree, {skipped} skipped (SHAKE / preHash), {time.time() - t0:.1f}s")
sys.exit(1 if bad else 0)
