// SPDX-License-Identifier: Apache-2.0
// PROJECT486 Quantum Shield — mutation / differential test of the SPHINCs- SLH-DSA-SHA2-128-24 EVM verifier.
// Every result here was also computed with an independent Python verifier (tools/slh_dsa_verify.py),
// itself validated against NIST ACVP SLH-DSA sigVer vectors.
pragma solidity ^0.8.28;

import "forge-std/Test.sol";
import "../src/sha/SLH-DSA-SHA2-128-24verifier.sol";

contract QS_SLH_DSA_SHA2_128_24_Mutation is Test {
    SLH_DSA_SHA2_128_24_Verifier verifier;
    string constant FIXTURE = "signers/slhvk-sha2-128-24/kat-counter0.json";
    bytes32 pkSeed;
    bytes32 pkRoot;
    bytes32 message;
    bytes sig;

    function setUp() public {
        verifier = new SLH_DSA_SHA2_128_24_Verifier();
        string memory json = vm.readFile(FIXTURE);
        pkSeed = vm.parseJsonBytes32(json, ".public_key.pkSeed");
        pkRoot = vm.parseJsonBytes32(json, ".public_key.pkRoot");
        message = vm.parseJsonBytes32(json, ".inputs.message_M");
        sig = vm.parseJsonBytes(json, ".signature");
    }

    function _flipSigRange(uint256 from, uint256 to) internal view returns (uint256 accepted) {
        bytes memory s = sig;
        for (uint256 i = from; i < to && i < s.length; i++) {
            s[i] = bytes1(uint8(s[i]) ^ 1);
            if (verifier.verify(pkSeed, pkRoot, message, s)) accepted++;
            s[i] = bytes1(uint8(s[i]) ^ 1);
        }
    }

    function testBaseline() public view {
        assertTrue(verifier.verify(pkSeed, pkRoot, message, sig));
    }

    // bit 0 of every signature byte, in four slices (3856 bytes total)
    function testSigFlips0() public view { assertEq(_flipSigRange(0, 964), 0); }
    function testSigFlips1() public view { assertEq(_flipSigRange(964, 1928), 0); }
    function testSigFlips2() public view { assertEq(_flipSigRange(1928, 2892), 0); }
    function testSigFlips3() public view { assertEq(_flipSigRange(2892, 3856), 0); }

    function testMessageBitFlips() public view {
        uint256 accepted;
        for (uint256 b = 0; b < 256; b++) if (verifier.verify(pkSeed, pkRoot, message ^ bytes32(uint256(1) << b), sig)) accepted++;
        assertEq(accepted, 0);
    }

    /// Flips in the 16 significant (top) bytes of pkSeed / pkRoot must be rejected.
    function testPublicKeyTopHalfBitFlips() public view {
        uint256 accepted;
        for (uint256 b = 128; b < 256; b++) {
            if (verifier.verify(pkSeed ^ bytes32(uint256(1) << b), pkRoot, message, sig)) accepted++;
            if (verifier.verify(pkSeed, pkRoot ^ bytes32(uint256(1) << b), message, sig)) accepted++;
        }
        assertEq(accepted, 0);
    }

    /// Bits in the unused low 16 bytes of pkSeed / pkRoot (non-canonical encodings) must never verify.
    function testPublicKeyLowHalfRejected() public view {
        uint256 accepted;
        uint256 reverted;
        for (uint256 b = 0; b < 128; b++) {
            (bool a1, bool r1) = _try(pkSeed ^ bytes32(uint256(1) << b), pkRoot);
            (bool a2, bool r2) = _try(pkSeed, pkRoot ^ bytes32(uint256(1) << b));
            if (a1) accepted++;
            if (a2) accepted++;
            if (r1) reverted++;
            if (r2) reverted++;
        }
        assertEq(accepted, 0);
        assertEq(reverted, 256, "verifier rejects non-canonical keys by reverting (Invalid public key)");
    }

    function _try(bytes32 s, bytes32 r) internal view returns (bool accepted, bool reverted) {
        try verifier.verify(s, r, message, sig) returns (bool ok) { return (ok, false); } catch { return (false, true); }
    }

    function testWrongLengths() public view {
        bytes memory shorter = new bytes(sig.length - 1);
        for (uint256 i; i < shorter.length; i++) shorter[i] = sig[i];
        bytes memory longer = bytes.concat(sig, hex"00");
        assertFalse(_safeVerify(shorter));
        assertFalse(_safeVerify(longer));
    }

    function _safeVerify(bytes memory s) internal view returns (bool) {
        try verifier.verify(pkSeed, pkRoot, message, s) returns (bool ok) { return ok; } catch { return false; }
    }
}
