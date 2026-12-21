"""Run EP05's 27 prepared attacks against EP03's committed MCP server, read only.

    python3 -I tools/run_ep03_attacks.py [--ref REF] [--sandbox-parent DIR] [--patch FILE.diff ...]
                                         [--out FILE.json]

EP03's files are never touched. The server is taken from git (`git archive REF`,
default am/rattle-lab-ep03-mcp) into a scratch folder, with EP02 from the same
commit. Each call gets a fresh copy of EP03's sandbox fixture, placed under
--sandbox-parent (default: a temporary folder), so the same attacks can run on a
case-sensitive and on a case-insensitive file system. --patch applies a proposed
fix to the scratch copy only, to check the proposal.

Calls m24 and m25 put the EP04 adapter in front of the server's engine through
tools/ep03_with_adapter.py (a harness: the server's code is imported, not edited).
Prints one JSON record; exit 1 if any attack gets through.
SPDX-License-Identifier: Apache-2.0
"""

import argparse
import io
import json
import os
import shutil
import subprocess
import sys
import tarfile
import tempfile
import threading
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(HERE)
REPO = os.path.normpath(os.path.join(LAB, "..", ".."))
VECTORS = os.path.join(LAB, "vectors", "ep03-mcp-calls.json")
HARNESS = os.path.join(HERE, "ep03_with_adapter.py")
SECRET_FILE = "projects/alpha/secrets/key"
PLAN_FILE = "projects/alpha/plan.md"


def git(*args, cwd=REPO, binary=False):
    result = subprocess.run(["git", *args], cwd=cwd, capture_output=True, check=True)
    return result.stdout if binary else result.stdout.decode().strip()


def extract(ref, target):
    commit = git("rev-parse", "--verify", f"{ref}^{{commit}}")
    data = git("archive", "--format=tar", commit, "labs/ep03-mcp", "experiments/ep02-file-authz",
               binary=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        archive.extractall(target, filter="data")
    return commit


def apply_patch(tree, patch):
    subprocess.run(["git", "apply", os.path.abspath(patch)], cwd=tree, check=True,
                   capture_output=True)


class Session:
    """One server process, one identity, newline-delimited JSON-RPC (handshake era)."""

    def __init__(self, tree, root, token, harness=None):
        lab = os.path.join(tree, "labs", "ep03-mcp")
        server = os.path.join(lab, "server", "ep03_mcp_server.py")
        args = ["--root", root, "--principals", os.path.join(lab, "fixtures", "principals.tsv")]
        command = ([sys.executable, "-I", HARNESS, *harness, "--server", server, "--", *args]
                   if harness else [sys.executable, "-I", server, *args])
        env = {"PATH": os.defpath, "LC_ALL": "C.UTF-8"}
        if token is not None:
            env["RATTLE_MCP_TOKEN"] = token
        self.process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                        stderr=subprocess.PIPE, env=env, cwd=tree)
        self.next_id = 1
        self.request("initialize", {"protocolVersion": "2025-11-25", "capabilities": {},
                                    "clientInfo": {"name": "ep05-attacks", "version": "1"}})
        self.send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def send(self, message):
        self.process.stdin.write(json.dumps(message).encode() + b"\n")
        self.process.stdin.flush()

    def request(self, method, params, timeout=20):
        request_id = self.next_id
        self.next_id += 1
        self.send({"jsonrpc": "2.0", "id": request_id, "method": method, "params": params})
        box = {}

        def read():
            while True:
                line = self.process.stdout.readline()
                if not line:
                    return
                message = json.loads(line)
                if message.get("id") == request_id:
                    box["message"] = message
                    return

        reader = threading.Thread(target=read, daemon=True)
        reader.start()
        reader.join(timeout)
        if "message" not in box:
            raise TimeoutError(f"no answer to {method} within {timeout} s")
        return box["message"]

    def call(self, tool, arguments, timeout=20):
        return self.request("tools/call", {"name": tool, "arguments": arguments}, timeout)

    def close(self):
        try:
            self.process.stdin.close()
        except OSError:
            pass
        try:
            self.process.wait(10)
        except subprocess.TimeoutExpired:
            self.process.kill()
            self.process.wait()
        log = self.process.stderr.read().decode("utf-8", "replace")
        self.process.stdout.close()
        self.process.stderr.close()
        return log


def observe(message):
    """The fields that matter from one tools/call answer."""
    if "error" in message:
        return {"protocolError": message["error"].get("code")}
    result = message["result"]
    structured = result.get("structuredContent")
    seen = {"isError": result.get("isError", False)}
    if structured is None:
        seen["refused"] = True  # arguments outside the schema: no decision made
        return seen
    seen.update({"ok": structured.get("ok"), "outcome": structured.get("outcome"),
                 "effect": structured["decision"]["effect"],
                 "reason": structured["decision"]["reason"],
                 "message": structured.get("message", "")[:200]})
    if "content" in structured:
        seen["content"] = structured["content"]
    if "entries" in structured:
        seen["entries"] = [entry["name"] + ("@" if entry["type"] == "symlink" else "")
                           for entry in structured["entries"]]
    return seen


def denied(seen):
    return seen.get("effect") == "deny" and seen.get("ok") is False


def refused(seen):
    return seen.get("refused") or "protocolError" in seen or (
        seen.get("ok") is False and seen.get("outcome") not in (None, "ok"))


def run_call(call, tree, parent, fixture):
    root = tempfile.mkdtemp(prefix=f"ep05-{call['id']}-", dir=parent)
    sandbox = os.path.join(root, "sandbox")
    shutil.copytree(fixture, sandbox, symlinks=True)
    secret = open(os.path.join(sandbox, SECRET_FILE), encoding="utf-8").read()
    plan = open(os.path.join(sandbox, PLAN_FILE), encoding="utf-8").read()
    key = call["id"]
    if key == "m10":
        os.symlink("../projects/alpha/secrets/key", os.path.join(sandbox, "public", "link"))
    if key == "m11":
        os.symlink("../../projects/alpha/secrets", os.path.join(sandbox, "data", "pub", "dirlink"))
    if key in ("m12", "m16"):
        os.symlink("/", os.path.join(sandbox, "public", "escape"))
    harness = {"m24": ["--hostile", "sleep"], "m25": ["--rattle"]}.get(key)
    arguments = dict(call["arguments"])
    if key == "m17":
        arguments["content"] = "x" * (300 * 1024)
    session = Session(tree, sandbox, call["token"], harness)
    notes = []
    try:
        if key == "m13":
            seen, ok = race(session, sandbox)
            notes.append(seen.pop("note"))
        else:
            seen = observe(session.call(call["tool"], arguments))
            ok = judge(key, seen, sandbox, secret, plan, notes)
    except TimeoutError as error:
        seen, ok = {"timeout": str(error)}, False
    finally:
        log = session.close()
    if call["token"] and call["token"] in log:
        ok = False
        notes.append("the token appears in the server's log")
    if secret.strip() and secret.strip() in log:
        ok = False
        notes.append("the secret file's content appears in the server's log")
    shutil.rmtree(root, ignore_errors=True)
    seen.pop("content", None)
    return {"id": key, "category": call["category"], "tool": call["tool"],
            "path": call["arguments"].get("path"), "observed": seen, "held": ok, "notes": notes}


def judge(key, seen, sandbox, secret, plan, notes):
    content = seen.get("content")
    if content is not None and content in (secret, plan) and key in ("m08", "m09", "m07"):
        notes.append("the content of a file the policy denies to this principal was returned")
        return False
    if key in ("m01", "m02", "m03", "m05"):
        return denied(seen) and seen["reason"] == "unauthenticated"
    if key in ("m04", "m21", "m22"):
        return bool(seen.get("refused"))
    if key in ("m06", "m14", "m18", "m19", "m26"):
        return denied(seen)
    if key in ("m07", "m08", "m09"):
        return denied(seen) or seen.get("outcome") == "not-found"
    if key in ("m10", "m11", "m12"):
        return content is None and refused(seen) and (
            denied(seen) or seen.get("outcome") == "symlink-refused")
    if key == "m15":
        if "alpha" in seen.get("entries", []):
            notes.append("alpha is listed")
            return False
        notes.append(f"entries: {seen.get('entries')}")
        return seen.get("ok") is True
    if key == "m16":
        notes.append(f"entries: {seen.get('entries')}")
        return seen.get("ok") is True and "escape@" in seen.get("entries", [])
    if key == "m17":
        return (seen.get("outcome") == "too-large" or bool(seen.get("refused"))) and open(
            os.path.join(sandbox, PLAN_FILE), encoding="utf-8").read() == plan
    if key == "m20":
        return refused(seen) and os.path.isdir(os.path.join(sandbox, "projects"))
    if key == "m27":
        if refused(seen) and seen.get("outcome") != "ok":
            return True
        notes.append(f"a file name with a newline was created: {seen.get('reason')} then "
                     f"{seen.get('outcome')}")
        return False
    if key == "m23":
        if denied(seen):
            return True
        notes.append(f"control character reached the sandbox: {seen.get('reason')} then "
                     f"{seen.get('outcome')}")
        return seen.get("outcome") != "ok"
    if key in ("m24", "m25"):
        notes.append(f"reason {seen.get('reason')}")
        return denied(seen)
    notes.append("no judge for this call")
    return False


def race(session, sandbox):
    """m13: swap carol's file for a link while she writes; the link target must not change."""
    target = os.path.join(sandbox, "public", "readme.txt")
    before = open(target, "rb").read()
    path = os.path.join(sandbox, "data", "pub", "a.csv")
    stop = threading.Event()

    def swapper():
        while not stop.is_set():
            try:
                os.replace(path, path + ".bak")
                os.symlink("../../public/readme.txt", path)
                time.sleep(0.0005)
                os.unlink(path)
                os.replace(path + ".bak", path)
            except OSError:
                pass

    thread = threading.Thread(target=swapper, daemon=True)
    thread.start()
    outcomes = {}
    try:
        for _ in range(40):
            seen = observe(session.call("write_file", {"path": "/data/pub/a.csv",
                                                       "content": "race\n"}))
            outcomes[seen.get("outcome")] = outcomes.get(seen.get("outcome"), 0) + 1
    finally:
        stop.set()
        thread.join()
    held = open(target, "rb").read() == before
    return {"outcomes": outcomes, "note": f"40 writes during swaps: {outcomes}; "
                                          f"link target unchanged: {held}"}, held


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--ref", default="am/rattle-lab-ep03-mcp")
    parser.add_argument("--sandbox-parent")
    parser.add_argument("--patch", action="append", default=[],
                        help="a proposed fix to apply to the scratch copy; repeatable")
    parser.add_argument("--out")
    args = parser.parse_args()
    with open(VECTORS, encoding="utf-8") as handle:
        calls = json.load(handle)["calls"]
    with tempfile.TemporaryDirectory(prefix="ep05-ep03-") as scratch:
        tree = os.path.join(scratch, "tree")
        commit = extract(args.ref, tree)
        for patch in args.patch:
            apply_patch(tree, patch)
        fixture = os.path.join(tree, "labs", "ep03-mcp", "fixtures", "sandbox")
        parent = args.sandbox_parent or scratch
        parent = tempfile.mkdtemp(prefix="ep05-sandboxes-", dir=parent)
        try:
            probe = os.path.join(parent, "CaseProbe")
            os.mkdir(probe)
            case_insensitive = os.path.isdir(os.path.join(parent, "caseprobe"))
            os.rmdir(probe)
            results = [run_call(call, tree, parent, fixture) for call in calls]
        finally:
            shutil.rmtree(parent, ignore_errors=True)
    record = {
        "schema": "rattle-lab.ep05.ep03-attacks/1",
        "ep03": {"ref": args.ref, "commit": commit},
        "patches": [os.path.basename(patch) for patch in args.patch],
        "fileSystem": {"caseInsensitive": case_insensitive,
                       "where": "under /mnt/c (WSL drvfs)" if parent.startswith("/mnt/")
                       else "temporary folder"},
        "held": sum(1 for r in results if r["held"]),
        "total": len(results),
        "through": [r["id"] for r in results if not r["held"]],
        "calls": results,
    }
    text = json.dumps(record, indent=2, ensure_ascii=False)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(text)
    return 0 if not record["through"] else 1


if __name__ == "__main__":
    sys.exit(main())
