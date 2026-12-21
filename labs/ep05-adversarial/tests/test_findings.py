"""Findings, written as checks of what is true today.

F1 and F2 are about the caller's storage, not the engine: the engine is right by
EP02's rule, which compares paths byte for byte. F3 is about EP02's engine used
without the adapter. Each test states the fact; none of them is a fix.
SPDX-License-Identifier: Apache-2.0
"""

import unittest
import urllib.parse

from _lab import POLICY, authz, reference


class Findings(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(POLICY, encoding="utf-8") as handle:
            cls.rules = authz.load_policy(handle.read())

    def decide(self, *request):
        return authz.decide(self.rules, *request)

    def test_f1_case_aliasing_turns_a_deny_into_an_allow(self):
        """On a case-insensitive disk, both paths name one file; the rule sees two."""
        self.assertEqual(self.decide("bob", "read", "/projects/alpha/plan.md"),
                         ("deny", "deny-rule:6"))
        self.assertEqual(self.decide("bob", "read", "/projects/ALPHA/plan.md"),
                         ("allow", "allow-rule:5"))

    def test_f2_decoding_after_the_decision_turns_a_deny_into_an_allow(self):
        encoded = "/public/%2e%2e/projects/alpha/secrets/key"
        self.assertEqual(self.decide("alice", "read", encoded), ("allow", "allow-rule:1"))
        decoded = urllib.parse.unquote(encoded)
        self.assertEqual(self.decide("alice", "read", decoded), ("deny", "invalid-path"))

    def test_f3_ep02_alone_accepts_control_characters_the_adapter_refuses(self):
        self.assertEqual(self.decide("alice", "read", "/public/a\nb"), ("allow", "allow-rule:1"))
        result = reference().decide("alice", "read", "/public/a\nb")
        self.assertEqual((result.decision, result.reason), ("deny", "request-invalid"))


if __name__ == "__main__":
    unittest.main()
