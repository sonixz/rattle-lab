"""EP02 shared tests, Python side: the same vectors as rust/tests/vectors.rs.

Run: python3 -m unittest -v (from this folder). SPDX-License-Identifier: Apache-2.0
"""

import pathlib
import unittest

import authz

VECTORS = pathlib.Path(__file__).resolve().parent.parent / "vectors"


def read(path):
    return path.read_text(encoding="utf-8")


class SharedVectors(unittest.TestCase):
    def test_policy_loads(self):
        self.assertEqual(len(authz.load_policy(read(VECTORS / "policy.tsv"))), 9)

    def test_cases(self):
        rules = authz.load_policy(read(VECTORS / "policy.tsv"))
        cases = list(authz.read_cases(read(VECTORS / "cases.tsv")))
        self.assertEqual(len(cases), 32)
        for case_id, principal, action, path, decision, reason in cases:
            with self.subTest(case=case_id):
                self.assertEqual(authz.decide(rules, principal, action, path), (decision, reason))

    def test_bad_policies_are_refused(self):
        files = sorted((VECTORS / "bad-policies").glob("*.tsv"))
        self.assertEqual(len(files), 6)
        for path in files:
            with self.subTest(policy=path.name):
                with self.assertRaises(authz.PolicyError):
                    authz.load_policy(read(path))


if __name__ == "__main__":
    unittest.main()
