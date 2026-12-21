"""Paths shared by the EP05 tests. SPDX-License-Identifier: Apache-2.0

The adapter under attack is EP04's, imported from labs/ep04-integration/adapter,
or from EP05_ADAPTER_DIR when tools/mutate_adapter.py runs the suite on a
weakened copy.
"""

import json
import os
import sys

TESTS = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(TESTS)
REPO = os.path.normpath(os.path.join(LAB, "..", ".."))
EP04 = os.path.join(REPO, "labs", "ep04-integration")
EP02 = os.path.join(REPO, "experiments", "ep02-file-authz")
POLICY = os.path.join(EP02, "vectors", "policy.tsv")
HOSTILE = os.path.join(LAB, "engines", "hostile.py")
VECTORS = os.path.join(LAB, "vectors")

sys.path.insert(0, os.path.join(EP02, "python"))
sys.path.insert(0, os.environ.get("EP05_ADAPTER_DIR") or os.path.join(EP04, "adapter"))

import authz  # noqa: E402,F401
import decision_engine  # noqa: E402,F401

REFERENCE = decision_engine.Engine("ep02-python-reference", False)


def hostile(mode, timeout=1.0, marker=None):
    command = [sys.executable, "-I", HOSTILE, mode] + ([marker] if marker else [])
    return decision_engine.DecisionEngine(command, POLICY, REFERENCE, timeout=timeout)


def reference():
    return decision_engine.DecisionEngine(
        [sys.executable, "-I", os.path.join(EP04, "backends", "reference_ep02.py")],
        POLICY, REFERENCE)


def vectors(name):
    with open(os.path.join(VECTORS, name), encoding="utf-8") as handle:
        return json.load(handle)
