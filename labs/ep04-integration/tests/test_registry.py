"""The registry: the reference engine says it is not Rattle; the Rattle slot is empty.

SPDX-License-Identifier: Apache-2.0
"""

import unittest

from _lab import POLICY, decision_engine as de


class Registry(unittest.TestCase):
    def test_reference_engine_is_not_rattle(self):
        entry = de.registry()["reference-ep02"]
        self.assertFalse(entry.expect.rattle)
        self.assertEqual(entry.status, "runs")
        result = de.open_engine("reference-ep02", POLICY).decide("alice", "read", "/public")
        self.assertTrue(result.allowed, result.detail)
        self.assertFalse(result.engine.rattle)

    def test_rattle_slot_has_no_program_and_denies(self):
        entry = de.registry()["rattle"]
        self.assertIsNone(entry.command)
        self.assertEqual(entry.status, "not-built")
        for request in [("alice", "read", "/public"), ("ops", "delete", "/")]:
            result = de.open_engine("rattle", POLICY).decide(*request)
            self.assertEqual((result.decision, result.fault), ("deny", de.ENGINE_UNAVAILABLE))
            self.assertFalse(result.allowed)


if __name__ == "__main__":
    unittest.main()
