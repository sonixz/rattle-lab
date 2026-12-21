"""Whatever the engine does wrong, the adapter answers deny, and says why.

SPDX-License-Identifier: Apache-2.0
"""

import sys
import time
import unittest

from _lab import POLICY, SCRIPTED, decision_engine as de

IDENTITY = de.Engine("ep02-python-reference", False)


def scripted(mode, timeout=1.0):
    return de.DecisionEngine([sys.executable, "-I", SCRIPTED, mode], POLICY, IDENTITY,
                             timeout=timeout)


class FailClosed(unittest.TestCase):
    def test_a_well_formed_allow_is_accepted(self):
        result = scripted("allow").decide("alice", "read", "/public")
        self.assertTrue(result.allowed, result.detail)

    def test_timeout_denies_within_the_limit(self):
        started = time.monotonic()
        result = scripted("sleep", timeout=0.5).decide("alice", "read", "/public")
        self.assertEqual((result.decision, result.fault), ("deny", de.ENGINE_TIMEOUT))
        self.assertLess(time.monotonic() - started, 3.0)

    def test_allow_then_non_zero_exit_denies(self):
        result = scripted("crash").decide("alice", "read", "/public")
        self.assertEqual((result.decision, result.fault), ("deny", de.ENGINE_CRASHED))

    def test_invalid_output_denies(self):
        for mode in ("garbage", "silent", "wrong-id"):
            with self.subTest(mode=mode):
                result = scripted(mode).decide("alice", "read", "/public")
                self.assertEqual((result.decision, result.fault),
                                 ("deny", de.ENGINE_INVALID_OUTPUT))

    def test_missing_program_denies(self):
        engine = de.DecisionEngine(["/nonexistent/engine"], POLICY, IDENTITY)
        result = engine.decide("alice", "read", "/public")
        self.assertEqual((result.decision, result.fault), ("deny", de.ENGINE_UNAVAILABLE))

    def test_identity_mismatch_denies(self):
        engine = de.DecisionEngine([sys.executable, "-I", SCRIPTED, "allow"], POLICY,
                                   de.Engine("rattle-file-authz", True))
        result = engine.decide("alice", "read", "/public")
        self.assertEqual((result.decision, result.fault), ("deny", de.ENGINE_INVALID_OUTPUT))


class Requests(unittest.TestCase):
    """Requests the adapter refuses before any engine is started."""

    def test_refused_requests(self):
        engine = de.DecisionEngine(["/nonexistent/engine"], POLICY, IDENTITY)
        for principal, action, path in [
            ("*", "read", "/public"),
            ("", "read", "/public"),
            (" alice", "read", "/public"),
            ("alice\t", "read", "/public"),
            ("alice", "read", "/public/a\nb"),
            ("alice", "read", "/public\x00"),
            ("alice", "read", "/public/\ud800"),
            ("alice", "read", "/" + "a" * 5000),
            ("alice", ["read"], "/public"),
            (None, "read", "/public"),
            ("alice", "read", b"/public"),
        ]:
            with self.subTest(principal=principal, action=action, path=str(path)[:40]):
                result = engine.decide(principal, action, path)
                self.assertEqual((result.decision, result.fault), ("deny", de.REQUEST_INVALID))

    def test_request_ids_are_fresh(self):
        engine = de.DecisionEngine(None, POLICY, IDENTITY)
        ids = {engine.decide("alice", "read", "/public").request_id for _ in range(50)}
        self.assertEqual(len(ids), 50)


if __name__ == "__main__":
    unittest.main()
