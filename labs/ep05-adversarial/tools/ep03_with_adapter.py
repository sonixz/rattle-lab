"""Harness: run EP03's server with the EP04 adapter in front of its engine.

    python3 -I ep03_with_adapter.py (--hostile MODE | --rattle | --reference) --server PATH -- ARGS

EP03's server module is imported from PATH and run as it is; only the name
`authz.decide` it calls is rebound, for this process, to a function that asks
the EP04 adapter. Nothing on disk changes. This is how EP05 checks that the
server keeps denying when the engine is slow, missing or lying, and a sketch
of how EP03 could adopt the adapter (proposal P4 in the EP05 README).
SPDX-License-Identifier: Apache-2.0
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(HERE)
EP04 = os.path.normpath(os.path.join(LAB, "..", "ep04-integration"))


def main(argv):
    split = argv.index("--")
    options, server_args = argv[:split], argv[split + 1:]
    server = options[options.index("--server") + 1]
    sys.path.insert(0, os.path.join(EP04, "adapter"))
    import decision_engine as de

    sys.path.insert(0, os.path.dirname(server))
    import ep03_mcp_server as ep03

    policy = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(
        server)))), "experiments", "ep02-file-authz", "vectors", "policy.tsv")
    if "--rattle" in options:
        engine = de.open_engine("rattle", policy)
    elif "--reference" in options:
        engine = de.open_engine("reference-ep02", policy)
    else:
        mode = options[options.index("--hostile") + 1]
        engine = de.DecisionEngine(
            [sys.executable, "-I", os.path.join(LAB, "engines", "hostile.py"), mode], policy,
            de.Engine("ep02-python-reference", False), timeout=1.0)

    def decide(_rules, principal, action, path):
        result = engine.decide(principal, action, path)
        return result.decision, result.reason

    ep03.authz.decide = decide
    return ep03.main(server_args)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
