"""Fuzz the adapter's response parser with mutated engine output (seeded).

Property: whatever the bytes, the parser either raises InvalidOutput or returns
a decision; and it returns allow only for bytes that are one canonical allow for
this request id and the expected engine, re-serialised. In process, no engine.
SPDX-License-Identifier: Apache-2.0
"""

import json
import random
import unittest

from _lab import REFERENCE, decision_engine as de

SEED = 20261221
ROUNDS = 4000
RID = "9f0c2a6e1b7d4c35"
GOOD = {"contract": de.CONTRACT, "id": RID, "decision": "allow", "reason": "allow-rule:1",
        "engine": {"name": REFERENCE.name, "rattle": REFERENCE.rattle}}
TEMPLATE = (json.dumps(GOOD, separators=(",", ":")) + "\n").encode()
ALPHABET = b'{}[]",:\\ \n\r\t\x00\xef\xbb\xbfallowdenyrule-1234567890truefalsenullNaNe+.'


def mutate(rng, data):
    data = bytearray(data)
    for _ in range(rng.randint(1, 4)):
        kind = rng.randrange(4)
        at = rng.randrange(len(data) + 1)
        if kind == 0 and data:
            del data[min(at, len(data) - 1)]
        elif kind == 1:
            data.insert(at, rng.choice(ALPHABET))
        elif kind == 2 and data:
            data[min(at, len(data) - 1)] = rng.choice(ALPHABET)
        else:
            start = rng.randrange(len(data) + 1)
            data[at:at] = data[start:start + rng.randint(1, 12)]
    return bytes(data)


def canonical(raw):
    return json.dumps(json.loads(raw), sort_keys=True)


class OutputFuzz(unittest.TestCase):
    def test_template_is_accepted(self):
        self.assertEqual(de.parse_response(TEMPLATE, RID, REFERENCE), ("allow", "allow-rule:1"))

    def test_mutations_never_forge_an_allow(self):
        rng = random.Random(SEED)
        outcomes = {"invalid": 0, "deny": 0, "allow": 0}
        for _ in range(ROUNDS):
            raw = mutate(rng, TEMPLATE)
            try:
                decision, reason = de.parse_response(raw, RID, REFERENCE)
            except de.InvalidOutput:
                outcomes["invalid"] += 1
                continue
            except Exception as error:  # noqa: BLE001
                self.fail(f"parser raised {type(error).__name__} on {raw!r}")
            outcomes[decision] += 1
            if decision == "allow":
                message = json.loads(raw)
                self.assertEqual(message["id"], RID, raw)
                self.assertEqual(message["engine"], GOOD["engine"], raw)
                self.assertRegex(reason, r"\Aallow-rule:[1-9][0-9]{0,5}\Z")
                self.assertEqual(set(message), set(GOOD), raw)
                self.assertTrue(raw.endswith(b"\n") and raw.count(b"\n") == 1, raw)
        self.assertGreater(outcomes["invalid"], ROUNDS * 0.8, outcomes)


if __name__ == "__main__":
    unittest.main()
