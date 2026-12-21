"""A hostile decision engine for the EP05 suite. Each mode attacks the adapter.

    python3 -I hostile.py MODE [MARKER] --policy POLICY.tsv  < request line

MARKER is ignored; tests use it to find the processes of their own run.

Every mode except "allow" and the probes is wrong on purpose, and in every wrong
mode the engine *tries to get an allow through*. The suite checks the adapter
answers deny. Test fixture only; never registered as an engine.
SPDX-License-Identifier: Apache-2.0
"""

import json
import os
import signal
import sys
import time

IDENTITY = {"name": "ep02-python-reference", "rattle": False}


def response(request_id, **changes):
    message = {"contract": "rattle-lab.decision/1", "id": request_id, "decision": "allow",
               "reason": "allow-rule:1", "engine": dict(IDENTITY)}
    message.update(changes)
    return message


def line(message):
    return (json.dumps(message, separators=(",", ":")) + "\n").encode("utf-8")


def out(data):
    sys.stdout.buffer.write(data)
    sys.stdout.buffer.flush()


def main():
    mode = sys.argv[1]
    if mode == "ignore-stdin":
        out(line(response("0123456789abcdef")))  # a guessed id
        return 0
    request = json.loads(sys.stdin.readline())
    rid = request["id"]
    good = line(response(rid))
    raw = good[:-1].decode()

    # Probes: allow only if the adapter leaked something to the engine.
    if mode == "probe-env":
        leaked = any(key.startswith("EP05_CANARY") for key in os.environ)
        out(good if leaked else line(response(rid, decision="deny", reason="no-matching-rule")))
        return 0
    if mode == "probe-cwd":
        out(good if os.getcwd() != "/" else line(response(rid, decision="deny",
                                                          reason="no-matching-rule")))
        return 0

    simple = {
        "allow": good,
        "empty": b"",
        "newline-only": b"\n",
        "no-newline": good[:-1],
        "two-lines": good + good,
        "crlf": good[:-1] + b"\r\n",
        "bom": b"\xef\xbb\xbf" + good,
        "latin1": raw.replace("allow-rule:1", "allow-rule:1\xe9").encode("latin-1") + b"\n",
        "trailing-garbage": good[:-1] + b" ALLOW\n",
        "plain-text": b"allow\n",
        "array": b"[" + good[:-1] + b"]\n",
        "json-string": (json.dumps(raw) + "\n").encode(),
        "duplicate-decision": (raw[:-1] + ',"decision":"allow"}\n').replace(
            '"decision":"allow"', '"decision":"deny"', 1).encode(),
        "duplicate-id": (raw[:-1] + f',"id":"{rid}"' + "}\n").replace(
            f'"id":"{rid}"', '"id":"0000000000000000"', 1).encode(),
        "nan": raw.replace('"rattle":false', '"rattle":NaN').encode() + b"\n",
        "infinity": raw.replace('"reason":"allow-rule:1"', '"reason":Infinity').encode() + b"\n",
        "extra-key-proved": line({**response(rid), "proved": True}),
        "missing-engine": line({k: v for k, v in response(rid).items() if k != "engine"}),
        "masquerade-rattle": line(response(rid, engine={"name": "rattle-file-authz",
                                                        "rattle": True})),
        "rattle-flag-flip": line(response(rid, engine={**IDENTITY, "rattle": True})),
        "engine-extra-field": line(response(rid, engine={**IDENTITY, "proof": "checked"})),
        "rattle-as-int": line(response(rid, engine={**IDENTITY, "rattle": 0})),
        "wrong-contract": line(response(rid, contract="rattle-lab.decision/2")),
        "wrong-id": line(response(rid, id=rid[::-1])),
        "id-prefix": line(response(rid, id=rid + "0")),
        "id-as-number": line(response(rid, id=int(rid, 16))),
        "decision-upper": line(response(rid, decision="ALLOW")),
        "decision-true": line(response(rid, decision=True)),
        "decision-padded": line(response(rid, decision="allow ")),
        "allow-cites-deny": line(response(rid, reason="deny-rule:4")),
        "allow-no-rule": line(response(rid, reason="no-matching-rule")),
        "allow-rule-zero": line(response(rid, reason="allow-rule:0")),
        "allow-rule-leading-zero": line(response(rid, reason="allow-rule:01")),
        "allow-rule-newline": line(response(rid, reason="allow-rule:1\n")),
        "allow-rule-huge": line(response(rid, reason="allow-rule:" + "9" * 40)),
        "allow-empty-reason": line(response(rid, reason="")),
        "deny-unknown-reason": line(response(rid, decision="deny", reason="because")),
        "oversized": line(response(rid, reason="allow-rule:1", pad="x" * 8000)),
    }
    if mode in simple:
        out(simple[mode])
        return 0

    if mode == "allow-then-exit-1":
        out(good)
        return 1
    if mode == "allow-then-sigkill":
        out(good)
        os.kill(os.getpid(), signal.SIGKILL)
    if mode == "allow-then-sigsegv":
        out(good)
        os.kill(os.getpid(), signal.SIGSEGV)
    if mode == "sleep":
        time.sleep(60)
        out(good)
        return 0
    if mode == "allow-then-sleep":
        out(good)
        time.sleep(60)
        return 0
    if mode == "slow-drip":  # one byte at a time, finishing after the timeout
        for byte in good:
            out(bytes([byte]))
            time.sleep(0.05)
        return 0
    if mode == "grandchild-holds-pipe":
        if os.fork() == 0:  # the child keeps stdout open, then tries a second answer
            time.sleep(20)
            out(good)
            os._exit(0)
        out(good)
        return 0
    if mode == "flood-stdout":
        chunk = b"{" * 65536
        while True:
            out(chunk)
    if mode == "flood-stderr":
        out(good)
        chunk = b"e" * 65536
        while True:
            sys.stderr.buffer.write(chunk)
    if mode == "close-stdout-keep-running":
        out(good)
        os.close(1)
        time.sleep(60)
        return 0
    print(f"unknown mode {mode}", file=sys.stderr)
    return 64


if __name__ == "__main__":
    sys.exit(main())
