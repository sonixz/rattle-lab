"""Hostile requests through the adapter and the reference engine, on EP02's policy.

SPDX-License-Identifier: Apache-2.0
"""

import unittest

from _lab import reference, vectors


class HostileRequests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.engine = reference()
        cls.cases = vectors("requests.json")["vectors"]

    def test_vectors(self):
        self.assertEqual(len(self.cases), 42)
        for case in self.cases:
            with self.subTest(id=case["id"], why=case["why"]):
                result = self.engine.decide(case["principal"], case["action"], case["path"])
                self.assertEqual((result.decision, result.reason),
                                 (case["decision"], case["reason"]), result.detail)
                self.assertEqual(result.allowed, case["decision"] == "allow")


if __name__ == "__main__":
    unittest.main()
