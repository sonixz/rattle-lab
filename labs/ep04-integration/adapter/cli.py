"""Run EP02-style cases through the adapter and an engine from the registry.

    python3 -I adapter/cli.py --engine reference-ep02 --policy POLICY.tsv --cases CASES.tsv

Prints `id<TAB>decision<TAB>reason` per case, as EP02's programs do, so the
output can be compared byte for byte with theirs. With --check, compares with
the expected decision and reason in the cases file and exits 1 on any
difference. Faults (adapter decisions) are reported on standard error.
SPDX-License-Identifier: Apache-2.0
"""

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import decision_engine  # noqa: E402


def read_cases(path):
    with open(path, encoding="utf-8") as handle:
        for line in handle.read().splitlines():
            if line.strip() == "" or line.startswith("#"):
                continue
            yield line.split("\t")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--engine", default="reference-ep02",
                        choices=sorted(decision_engine.registry()))
    parser.add_argument("--policy", required=True)
    parser.add_argument("--cases", required=True)
    parser.add_argument("--timeout", type=float, default=decision_engine.DEFAULT_TIMEOUT)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)
    engine = decision_engine.open_engine(args.engine, args.policy, timeout=args.timeout)
    differences = 0
    for fields in read_cases(args.cases):
        case_id, principal, action, path = fields[:4]
        result = engine.decide(principal, action, path)
        print(f"{case_id}\t{result.decision}\t{result.reason}")
        if result.fault:
            print(f"{case_id}: {result.fault}: {result.detail}", file=sys.stderr)
        if args.check and len(fields) >= 6 and (result.decision, result.reason) != tuple(fields[4:6]):
            differences += 1
            print(f"{case_id}: expected {fields[4]} {fields[5]}", file=sys.stderr)
    return 1 if differences else 0


if __name__ == "__main__":
    sys.exit(main())
