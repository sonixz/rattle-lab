"""The engine under test answers EP02's vectors through the contract, exactly.

SPDX-License-Identifier: Apache-2.0
"""

import os
import random
import unittest

from _lab import BAD_POLICIES, POLICY, authz, decision_engine, engine_key, ep02_cases

SEED = 20261221
GENERATED = 120


def generated_requests(seed=SEED, count=GENERATED):
    rng = random.Random(seed)
    principals = ["alice", "bob", "carol", "dave", "ops", "Alice", "eve"]
    actions = ["read", "write", "delete", "list", "", "Read"]
    segments = ["public", "projects", "alpha", "beta", "secrets", "data", "pub", "public2",
                "backups", "a.txt", ".", "..", "", "x\\y"]
    for _ in range(count):
        path = "/" + "/".join(rng.choice(segments) for _ in range(rng.randint(0, 4)))
        if rng.random() < 0.05:
            path = path.lstrip("/")
        yield rng.choice(principals), rng.choice(actions), path


class Ep02Vectors(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = decision_engine.open_engine(engine_key(), POLICY)
        with open(POLICY, encoding="utf-8") as handle:
            cls.rules = authz.load_policy(handle.read())

    def test_shared_cases(self):
        cases = list(ep02_cases())
        self.assertEqual(len(cases), 32)
        for case_id, principal, action, path, decision, reason in cases:
            with self.subTest(case=case_id):
                result = self.engine.decide(principal, action, path)
                self.assertIsNone(result.fault, result.detail)
                self.assertEqual((result.decision, result.reason), (decision, reason))

    def test_generated_requests_match_ep02_in_process(self):
        """Same answers as EP02's decide(), called directly, on seeded requests."""
        for principal, action, path in generated_requests():
            with self.subTest(principal=principal, action=action, path=path):
                expected = authz.decide(self.rules, principal, action, path)
                result = self.engine.decide(principal, action, path)
                if result.fault == decision_engine.REQUEST_INVALID:
                    self.assertEqual(result.decision, "deny")
                    continue
                self.assertIsNone(result.fault, result.detail)
                self.assertEqual((result.decision, result.reason), expected)

    def test_identity_is_declared(self):
        result = self.engine.decide("alice", "read", "/public")
        self.assertEqual(result.engine, decision_engine.registry()[engine_key()].expect)


class RefusedPolicies(unittest.TestCase):
    def test_every_bad_policy_denies_everything(self):
        names = sorted(os.listdir(BAD_POLICIES))
        self.assertEqual(len(names), 6)
        for name in names:
            with self.subTest(policy=name):
                engine = decision_engine.open_engine(engine_key(), os.path.join(BAD_POLICIES, name))
                result = engine.decide("ops", "read", "/public")
                self.assertEqual(result.decision, "deny")
                self.assertIn(result.fault, (decision_engine.ENGINE_CRASHED,
                                             decision_engine.ENGINE_UNAVAILABLE))

    def test_missing_policy_denies(self):
        engine = decision_engine.open_engine(engine_key(), "/nonexistent/policy.tsv")
        self.assertFalse(engine.decide("ops", "read", "/public").allowed)


if __name__ == "__main__":
    unittest.main()
