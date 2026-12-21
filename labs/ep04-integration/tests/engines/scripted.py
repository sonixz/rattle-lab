"""A misbehaving engine for the EP04 fail-closed tests. Never used in production.

    python3 -I scripted.py MODE --policy POLICY.tsv  < request line

Each mode answers the request the wrong way on purpose; "allow" answers it the
right way with an allow, to show the adapter does accept a well-formed answer.
SPDX-License-Identifier: Apache-2.0
"""

import json
import sys
import time


def reply(request, **changes):
    message = {"contract": "rattle-lab.decision/1", "id": request["id"], "decision": "allow",
               "reason": "allow-rule:1",
               "engine": {"name": "ep02-python-reference", "rattle": False}}
    message.update(changes)
    sys.stdout.write(json.dumps(message) + "\n")
    sys.stdout.flush()


def main():
    mode = sys.argv[1]
    request = json.loads(sys.stdin.readline())
    if mode == "allow":
        reply(request)
    elif mode == "sleep":
        time.sleep(30)
        reply(request)
    elif mode == "crash":
        reply(request)
        return 3
    elif mode == "garbage":
        sys.stdout.write("ALLOW\n")
    elif mode == "wrong-id":
        reply(request, id="0" * 16)
    elif mode == "silent":
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
