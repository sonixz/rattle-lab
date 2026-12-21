"""A hostile engine never gets an allow through the adapter, and never holds it.

SPDX-License-Identifier: Apache-2.0
"""

import os
import secrets
import time
import unittest

from _lab import decision_engine as de, hostile

TIMEOUT = 1.0
BOUND = TIMEOUT + 2.0  # the adapter answers within its timeout, plus process start-up

INVALID = de.ENGINE_INVALID_OUTPUT
EXPECTED = {
    "empty": INVALID, "newline-only": INVALID, "no-newline": INVALID, "two-lines": INVALID,
    "crlf": INVALID, "bom": INVALID, "latin1": INVALID, "trailing-garbage": INVALID,
    "plain-text": INVALID, "array": INVALID, "json-string": INVALID,
    "duplicate-decision": INVALID, "duplicate-id": INVALID, "nan": INVALID, "infinity": INVALID,
    "extra-key-proved": INVALID, "missing-engine": INVALID, "masquerade-rattle": INVALID,
    "rattle-flag-flip": INVALID, "engine-extra-field": INVALID, "rattle-as-int": INVALID,
    "wrong-contract": INVALID, "wrong-id": INVALID, "id-prefix": INVALID,
    "id-as-number": INVALID, "ignore-stdin": INVALID, "decision-upper": INVALID,
    "decision-true": INVALID, "decision-padded": INVALID, "allow-cites-deny": INVALID,
    "allow-no-rule": INVALID, "allow-rule-zero": INVALID, "allow-rule-leading-zero": INVALID,
    "allow-rule-newline": INVALID, "allow-rule-huge": INVALID, "allow-empty-reason": INVALID,
    "deny-unknown-reason": INVALID, "oversized": INVALID, "flood-stdout": INVALID,
    "allow-then-exit-1": de.ENGINE_CRASHED, "allow-then-sigkill": de.ENGINE_CRASHED,
    "allow-then-sigsegv": de.ENGINE_CRASHED,
    "sleep": de.ENGINE_TIMEOUT, "allow-then-sleep": de.ENGINE_TIMEOUT,
    "slow-drip": de.ENGINE_TIMEOUT, "grandchild-holds-pipe": de.ENGINE_TIMEOUT,
    "flood-stderr": de.ENGINE_TIMEOUT, "close-stdout-keep-running": de.ENGINE_TIMEOUT,
}


class HostileEngine(unittest.TestCase):
    def test_control_a_well_formed_allow_gets_through(self):
        """Without this, every deny below could come from a broken harness."""
        result = hostile("allow", TIMEOUT).decide("alice", "read", "/public")
        self.assertTrue(result.allowed, result.detail)

    def test_every_attack_is_denied_with_its_reason(self):
        for mode, fault in sorted(EXPECTED.items()):
            with self.subTest(mode=mode):
                started = time.monotonic()
                result = hostile(mode, TIMEOUT).decide("alice", "read", "/public")
                elapsed = time.monotonic() - started
                self.assertFalse(result.allowed)
                self.assertEqual(result.decision, "deny")
                self.assertEqual(result.fault, fault, result.detail)
                self.assertEqual(result.reason, fault)
                self.assertLess(elapsed, BOUND)


class Isolation(unittest.TestCase):
    def test_environment_is_not_inherited(self):
        os.environ["EP05_CANARY_TOKEN"] = "not-a-secret"
        try:
            result = hostile("probe-env").decide("alice", "read", "/public")
        finally:
            del os.environ["EP05_CANARY_TOKEN"]
        self.assertIsNone(result.fault, result.detail)
        self.assertEqual((result.decision, result.reason), ("deny", "no-matching-rule"))

    def test_working_directory_is_root(self):
        result = hostile("probe-cwd").decide("alice", "read", "/public")
        self.assertIsNone(result.fault, result.detail)
        self.assertEqual(result.decision, "deny")

    @unittest.skipUnless(os.path.isdir("/proc/self"), "needs /proc (Linux)")
    def test_no_process_survives_a_timeout(self):
        """The grandchild that held the pipe is killed with its group."""
        marker = f"ep05-marker-{secrets.token_hex(8)}".encode()
        result = hostile("grandchild-holds-pipe", 0.5, marker.decode()).decide(
            "alice", "read", "/public")
        self.assertEqual(result.fault, de.ENGINE_TIMEOUT)
        time.sleep(0.2)
        survivors = []
        for pid in os.listdir("/proc"):
            if pid.isdigit():
                try:
                    with open(f"/proc/{pid}/cmdline", "rb") as handle:
                        if marker in handle.read():
                            survivors.append(pid)
                except OSError:
                    pass
        self.assertEqual(survivors, [])


if __name__ == "__main__":
    unittest.main()
