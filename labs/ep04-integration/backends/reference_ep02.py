"""Reference decision engine for contract rattle-lab.decision/1. NOT Rattle.

It runs EP02's Python engine (experiments/ep02-file-authz/python/authz.py),
imported as it is on main, not copied, behind the EP04 contract:

    python3 -I reference_ep02.py --policy POLICY.tsv  < one JSON request line

It answers with one JSON line and exit status 0, or fails with a non-zero
status (bad arguments, policy refused, malformed request). It names itself
"ep02-python-reference" with "rattle": false, and the adapter refuses any other
identity for this backend. Nothing here is compiled by Rattle or proved.

SPDX-License-Identifier: Apache-2.0
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.normpath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "experiments", "ep02-file-authz", "python"))

import authz  # noqa: E402  (EP02, unchanged)

CONTRACT = "rattle-lab.decision/1"
IDENTITY = {"name": "ep02-python-reference", "rattle": False}
REQUEST_KEYS = {"contract", "id", "principal", "action", "path"}


def fail(message, status=2):
    print(f"reference_ep02: {message}", file=sys.stderr)
    return status


def main(argv):
    if len(argv) != 3 or argv[1] != "--policy":
        return fail("usage: reference_ep02.py --policy POLICY.tsv")
    try:
        with open(argv[2], encoding="utf-8") as handle:
            rules = authz.load_policy(handle.read())
    except (OSError, UnicodeDecodeError) as error:
        return fail(f"cannot read policy: {type(error).__name__}")
    except authz.PolicyError as error:
        return fail(f"policy refused: {error}")
    line = sys.stdin.buffer.readline(1 << 16)
    try:
        request = json.loads(line.decode("utf-8"))
    except (UnicodeDecodeError, ValueError):
        return fail("request is not one JSON line")
    if type(request) is not dict or set(request) != REQUEST_KEYS:
        return fail("request does not follow the contract")
    if request["contract"] != CONTRACT:
        return fail("wrong contract")
    if not all(type(request[key]) is str for key in REQUEST_KEYS):
        return fail("request fields must be strings")
    decision, reason = authz.decide(rules, request["principal"], request["action"],
                                    request["path"])
    response = {"contract": CONTRACT, "id": request["id"], "decision": decision,
                "reason": reason, "engine": IDENTITY}
    sys.stdout.write(json.dumps(response, separators=(",", ":")) + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
