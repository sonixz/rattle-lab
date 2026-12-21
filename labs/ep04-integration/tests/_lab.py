"""Paths shared by the EP04 tests. SPDX-License-Identifier: Apache-2.0"""

import os
import sys

TESTS = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(TESTS)
REPO = os.path.normpath(os.path.join(LAB, "..", ".."))
EP02 = os.path.join(REPO, "experiments", "ep02-file-authz")
POLICY = os.path.join(EP02, "vectors", "policy.tsv")
CASES = os.path.join(EP02, "vectors", "cases.tsv")
BAD_POLICIES = os.path.join(EP02, "vectors", "bad-policies")
SCRIPTED = os.path.join(TESTS, "engines", "scripted.py")

sys.path.insert(0, os.path.join(LAB, "adapter"))
sys.path.insert(0, os.path.join(EP02, "python"))

import authz  # noqa: E402,F401  (EP02's engine, for the differential test)
import decision_engine  # noqa: E402,F401


def engine_key():
    """The engine under test: EP04_ENGINE, else the reference engine."""
    return os.environ.get("EP04_ENGINE", "reference-ep02")


def ep02_cases():
    with open(CASES, encoding="utf-8") as handle:
        for line in handle.read().splitlines():
            if line.strip() and not line.startswith("#"):
                yield line.split("\t")
