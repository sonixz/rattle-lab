"""A minimal file authorization engine (EP02 experiment, Python version).

Same rules as rust/src/lib.rs, line for line: deny overrides allow, no matching
rule means deny, and a path that is not a clean absolute path is denied.
Standard library only. SPDX-License-Identifier: Apache-2.0
"""

import sys

EFFECTS = ("allow", "deny")
ACTIONS = ("read", "write", "delete")


class PolicyError(ValueError):
    """A policy file that does not follow the format is refused as a whole."""


def parse_path(path):
    """Split an absolute path into segments, or return None if it is not clean."""
    if not path.startswith("/"):
        return None
    if path == "/":
        return []
    segments = path[1:].split("/")
    for segment in segments:
        if segment == "" or "\\" in segment or "\0" in segment:
            return None
        if segment in (".", ".."):  # MUTANT:M3
            return None
    return segments


def covers(prefix, segments):
    """True if the rule's prefix covers the path, by whole segments."""
    return segments[: len(prefix)] == prefix  # MUTANT:M2


def load_policy(text):
    rules = []
    for number, line in enumerate(text.splitlines(), 1):
        if line.strip() == "" or line.startswith("#"):
            continue
        fields = line.split("\t")
        if len(fields) != 4:
            raise PolicyError(f"line {number}: expected 4 tab-separated fields")
        effect, principal, action, prefix = fields
        if effect not in EFFECTS:
            raise PolicyError(f"line {number}: unknown effect {effect!r}")
        if principal == "":
            raise PolicyError(f"line {number}: empty principal")
        if action != "*" and action not in ACTIONS:
            raise PolicyError(f"line {number}: unknown action {action!r}")
        segments = parse_path(prefix)
        if segments is None:
            raise PolicyError(f"line {number}: prefix is not a clean absolute path")
        rules.append((effect, principal, action, prefix, segments))
    return rules


def decide(rules, principal, action, path):
    """Return (decision, reason) for one request."""
    if action not in ACTIONS:
        return ("deny", "invalid-action")
    segments = parse_path(path)
    if segments is None:
        return ("deny", "invalid-path")
    first_deny = None
    first_allow = None
    for index, (effect, rule_principal, rule_action, _prefix, prefix_segments) in enumerate(
        rules, 1
    ):
        if rule_principal not in ("*", principal):
            continue
        if rule_action not in ("*", action):
            continue
        if not covers(prefix_segments, segments):
            continue
        if effect == "deny" and first_deny is None:
            first_deny = index
        if effect == "allow" and first_allow is None:
            first_allow = index
        # MUTANT:M1
    if first_deny is not None:
        return ("deny", f"deny-rule:{first_deny}")
    if first_allow is not None:
        return ("allow", f"allow-rule:{first_allow}")
    return ("deny", "no-matching-rule")


def read_cases(text):
    for line in text.splitlines():
        if line.strip() == "" or line.startswith("#"):
            continue
        fields = line.split("\t")
        yield fields


def main(argv):
    if len(argv) != 3:
        print("usage: authz.py POLICY.tsv CASES.tsv", file=sys.stderr)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as handle:
            rules = load_policy(handle.read())
    except PolicyError as error:
        print(f"policy refused: {error}", file=sys.stderr)
        return 2
    with open(argv[2], encoding="utf-8") as handle:
        for fields in read_cases(handle.read()):
            case_id, principal, action, path = fields[:4]
            decision, reason = decide(rules, principal, action, path)
            print(f"{case_id}\t{decision}\t{reason}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
