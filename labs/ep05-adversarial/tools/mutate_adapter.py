"""Weaken EP04's adapter on purpose, one way at a time, and run the EP05 suite.

    python3 -I tools/mutate_adapter.py [--out FILE.json]

For each mutant: copy labs/ep04-integration/adapter to a temporary folder,
make one change, run `python3 -I -m unittest discover -s tests` with
EP05_ADAPTER_DIR pointing at the copy, and record which tests fail. The suite
is useful only if every mutant makes it fail, except the ones marked
equivalent (they cannot change any outcome, and the record says why). The unchanged adapter runs first
and must pass. Prints one JSON record; exit 1 if any mutant survives.
SPDX-License-Identifier: Apache-2.0
"""

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
LAB = os.path.dirname(HERE)
ADAPTER = os.path.normpath(os.path.join(LAB, "..", "ep04-integration", "adapter"))

MUTANTS = [
    ("A01", "duplicate JSON keys accepted (last one wins)",
     "object_pairs_hook=_no_duplicates, ", ""),
    ("A02", "response id not checked",
     ' or message["id"] != request_id', ""),
    ("A03", "engine identity not checked",
     "!= expect:", "!= expect and False:"),
    ("A04", "exit status ignored",
     "if code != 0:", "if False:"),
    ("A05", "an allow may cite any reason",
     'if not match or match.group(1) != "allow":', "if False:"),
    ("A06", "several lines accepted",
     'if b"\\n" in body or b"\\r" in body:', "if False:"),
    ("A07", "engine inherits the caller's environment",
     'env = {"PATH": os.defpath, "LC_ALL": "C.UTF-8", "PYTHONIOENCODING": "utf-8"}',
     "env = dict(os.environ)"),
    ("A08", "only the engine is killed, not its process group",
     "os.killpg(process.pid, signal.SIGKILL)", "process.kill()"),
    ("A09", "control characters passed to the engine",
     "if _has_control(value):", "if False:"),
    ("A10", "wildcard principal passed to the engine",
     'if principal == "*":', "if False:"),
    ("A11", "no limit on output size",
     "if len(out) > max_output:", "if False:"),
    ("A12", "NaN and Infinity accepted",
     ", parse_constant=_reject_constant", ""),
]

# Mutants that cannot change any outcome today: kept to show it, not counted.
EQUIVALENT = {
    "A12": "every field is type-checked (str, bool, object), so a NaN or Infinity is refused "
           "there anyway; the explicit check is defence in depth",
}


def run_suite(adapter_dir):
    env = dict(os.environ, EP05_ADAPTER_DIR=adapter_dir)
    started = time.monotonic()
    process = subprocess.run(
        [sys.executable, "-I", "-m", "unittest", "discover", "-s", "tests"],
        cwd=LAB, env=env, capture_output=True, text=True, timeout=900,
    )
    failed = sorted(set(re.findall(r"^(?:FAIL|ERROR): (\S+) \(([^)]+)\)", process.stderr,
                                   re.MULTILINE)))
    summary = process.stderr.strip().splitlines()[-1:] or [""]
    return {
        "exit": process.returncode,
        "failed": [f"{where}.{name}" for name, where in failed],
        "summary": summary[0],
        "seconds": round(time.monotonic() - started, 1),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out")
    args = parser.parse_args()
    record = {"schema": "rattle-lab.ep05.adapter-mutations/1", "baseline": None, "mutants": []}
    with tempfile.TemporaryDirectory(prefix="ep05-mutant-") as scratch:
        record["baseline"] = run_suite(ADAPTER)
        for key, what, old, new in MUTANTS:
            target = os.path.join(scratch, key)
            shutil.copytree(ADAPTER, target, ignore=shutil.ignore_patterns("__pycache__"))
            path = os.path.join(target, "decision_engine.py")
            with open(path, encoding="utf-8") as handle:
                source = handle.read()
            count = source.count(old)
            if count != 1:
                record["mutants"].append({"id": key, "what": what,
                                          "error": f"pattern found {count} times"})
                continue
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(source.replace(old, new))
            result = run_suite(target)
            result.update({"id": key, "what": what, "killed": result["exit"] != 0})
            if key in EQUIVALENT:
                result["equivalent"] = EQUIVALENT[key]
            record["mutants"].append(result)
            label = "killed" if result["killed"] else (
                "survived (equivalent)" if key in EQUIVALENT else "SURVIVED")
            print(f"{key} {label} "
                  f"({len(result['failed'])} failing) {what}", file=sys.stderr)
    record["baseline_passed"] = record["baseline"]["exit"] == 0
    counted = [m for m in record["mutants"] if m["id"] not in EQUIVALENT]
    record["killed"] = sum(1 for m in counted if m.get("killed"))
    record["total"] = len(counted)
    record["equivalent"] = sorted(EQUIVALENT)
    text = json.dumps(record, indent=2)
    if args.out:
        with open(args.out, "w", encoding="utf-8") as handle:
            handle.write(text + "\n")
    print(text)
    ok = record["baseline_passed"] and record["killed"] == record["total"]
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
