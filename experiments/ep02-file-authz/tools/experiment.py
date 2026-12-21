"""Run the EP02 experiment end to end and print a JSON record.

1. The shared tests in Python and in Rust.
2. Differential run: both command-line programs on the shared cases and on
   generated requests; their outputs must be byte for byte the same.
3. Mutation run: the same logical mutation applied to each language, on a
   copy; the shared tests must fail (the mutant is "killed").

Standard library only. Times come from /proc/uptime when it exists, because the
wall clock of the maintainer host (WSL2) is not monotonic.
4. With --antt (and --antt-core), the AnTT model in antt/: checked, reported,
   rechecked by both kernels, and refused once mutation M1 is applied to it.

Usage: python3 tools/experiment.py [--generated N] [--seed S] [--antt PATH [--antt-core PATH]]
SPDX-License-Identifier: Apache-2.0
"""

import argparse
import difflib
import json
import os
import pathlib
import platform
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = pathlib.Path(__file__).resolve().parent.parent

# The same logical mutation in each language: exact text, which must occur once.
MUTATIONS = {
    "M1": {
        "what": "first match wins: a later deny no longer overrides an earlier allow",
        "python": ("        # MUTANT:M1\n", "        break  # MUTANT:M1\n"),
        "rust": ("        // MUTANT:M1\n", "        break; // MUTANT:M1\n"),
        "antt": (
            "decide (more allow rest) = no_deny_left rest -- MUTANT:M1",
            "decide (more allow rest) = permit -- MUTANT:M1",
        ),
    },
    "M2": {
        "what": "raw string prefix instead of whole segments: /data/pub covers /data/public",
        "python": (
            "return segments[: len(prefix)] == prefix  # MUTANT:M2",
            'return "/".join(segments).startswith("/".join(prefix))  # MUTANT:M2',
        ),
        "rust": (
            "segments.len() >= prefix.len() && segments[..prefix.len()] == *prefix // MUTANT:M2",
            'segments.join("/").starts_with(&prefix.join("/")) // MUTANT:M2',
        ),
    },
    "M3": {
        "what": "'.' and '..' segments accepted: /public/../projects passes the check",
        "python": ('if segment in (".", ".."):  # MUTANT:M3', "if False:  # MUTANT:M3"),
        "rust": ('if segment == "." || segment == ".." {', "if false {"),
    },
}

SOURCE = {"python": "python/authz.py", "rust": "rust/src/lib.rs"}


def now():
    try:
        with open("/proc/uptime", encoding="ascii") as handle:
            return float(handle.read().split()[0])
    except OSError:
        return time.monotonic()


def run(command, cwd, env=None):
    start = now()
    done = subprocess.run(command, cwd=cwd, env=env, capture_output=True, text=True)
    return done.returncode, round(now() - start, 2), done.stdout, done.stderr


def cargo_env(target):
    env = dict(os.environ)
    env["CARGO_TARGET_DIR"] = str(target)
    return env


def python_tests(folder):
    return run([sys.executable, "-m", "unittest", "-q"], folder / "python")


def rust_tests(folder, target):
    return run(["cargo", "test", "--offline", "-q"], folder / "rust", cargo_env(target))


def caught_by(output):
    """Case ids and bad-policy files that a failing test run names, in both languages' wording."""
    names = set(re.findall(r"case='(c\d+)'", output)) | set(re.findall(r"^(c\d+): expected", output, re.M))
    names |= set(re.findall(r"policy='([\w-]+\.tsv)'", output)) | set(re.findall(r"([\w-]+\.tsv) should be refused", output))
    return sorted(names)


def generate(count, seed):
    """Requests built from names, actions and path pieces that the policy cares about."""
    rng = random.Random(seed)
    principals = ["alice", "bob", "carol", "ops", "dave", "mallory", "*"]
    actions = ["read", "write", "delete", "execute", "*", "READ"]
    pieces = [
        "public", "publicity", "projects", "alpha", "beta", "secrets", "backups",
        "data", "pub", "tmp", "a.csv", "key", "..", ".", "", "a\\b",
    ]
    lines = []
    for number in range(1, count + 1):
        depth = rng.randint(0, 4)
        path = "/" + "/".join(rng.choice(pieces) for _ in range(depth))
        if rng.random() < 0.05:
            path = path.lstrip("/")
        lines.append(f"g{number:05d}\t{rng.choice(principals)}\t{rng.choice(actions)}\t{path}")
    return "\n".join(lines) + "\n"


def antt_checks(args, scratch, keep):
    """Check the model, then the model with mutation M1; every run without the cache."""
    env = dict(os.environ, TERM="dumb", ANTT_CACHE_DIR=str(scratch / "antt-cache"))
    result = {"version": subprocess.run([args.antt, "--version"], capture_output=True, text=True).stdout.strip()}
    model = ROOT / "antt"
    code, seconds, out, err = run([args.antt, "check", "--no-cache", "src"], model, env)
    keep("antt-check-model.txt", out + err)
    result["model"] = {"exit": code, "seconds": seconds, "summary": (out + err).strip().splitlines()[-1:]}
    code, _, out, _ = run([args.antt, "report", "--no-cache", "src/Lib.antt"], model, env)
    keep("antt-report-model.json", out)
    report = json.loads(out) if code == 0 else {}
    result["model"]["verdict"] = report.get("verdict")
    result["model"]["trust"] = report.get("trust")
    if args.antt_core:
        core = scratch / "authz.core.antt"
        code, _, out, _ = run([args.antt, "print", "--no-cache", "src/Lib.antt"], model, env)
        core.write_text(out, encoding="utf-8")
        shows = []
        for name in ("deny_overrides", "permit_needs_allow", "default_deny"):
            shows += ["--show", f"authz.{name}.@unfolding"]
        code, seconds, out, err = run([args.antt_core, "--kernel", "both", *shows, str(core)], model, env)
        keep("antt-core-both-kernels.txt", out + err)
        lines = (out + err).splitlines()
        result["kernels"] = {
            "exit": code,
            "seconds": seconds,
            "lines": [line for line in lines if line.startswith(("kernel:", "checked:", "native", "-- it rests", "passed"))],
        }
    copy = scratch / "antt-mutant"
    shutil.copytree(model, copy)
    source = copy / "src" / "Lib.antt"
    text = source.read_text(encoding="utf-8")
    old, new = MUTATIONS["M1"]["antt"]
    if text.count(old) != 1:
        raise SystemExit(f"M1 antt: mutation text found {text.count(old)} times")
    mutated = text.replace(old, new)
    source.write_text(mutated, encoding="utf-8")
    keep("mutation-M1-antt.diff", "".join(difflib.unified_diff(
        text.splitlines(True), mutated.splitlines(True), "a/antt/src/Lib.antt", "b/antt/src/Lib.antt")))
    code, seconds, out, err = run([args.antt, "check", "--no-cache", "src"], copy, env)
    keep("antt-check-mutant-M1.txt", out + err)
    result["mutant_M1"] = {
        "exit": code,
        "seconds": seconds,
        "summary": (out + err).strip().splitlines()[-1:],
        "first_error": next((line for line in (out + err).splitlines() if line.startswith("src/Lib.antt:")), None),
    }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--generated", type=int, default=5000)
    parser.add_argument("--seed", type=int, default=20261221)
    parser.add_argument("--antt", help="path to an antt executable built at the upstream pin")
    parser.add_argument("--antt-core", help="path to the antt-core executable of the same build")
    parser.add_argument("--out-dir", help="folder for the raw outputs: per-case decisions, mutation diffs, tool output")
    args = parser.parse_args()
    out_dir = pathlib.Path(args.out_dir) if args.out_dir else None
    if out_dir:
        out_dir.mkdir(parents=True, exist_ok=True)

    hide = []  # local paths are replaced before anything is written, so the record holds none

    def keep(name, text):
        for path, label in hide:
            text = text.replace(path, label)
        if out_dir:
            (out_dir / name).write_text(text, encoding="utf-8")

    record = {
        "host": {"machine": platform.machine(), "python": platform.python_version()},
        "tests": {},
        "differential": {},
        "mutations": {},
    }
    record["host"]["rustc"] = subprocess.run(
        ["rustc", "--version"], capture_output=True, text=True
    ).stdout.strip()
    with tempfile.TemporaryDirectory(prefix="ep02-") as scratch:
        scratch = pathlib.Path(scratch)
        target = scratch / "target"
        hide.extend([(str(scratch), "<scratch>"), (str(ROOT), "<experiment>"), (os.path.expanduser("~"), "<home>")])

        code, seconds, _, err = python_tests(ROOT)
        keep("tests-python.txt", err)
        record["tests"]["python"] = {"exit": code, "seconds": seconds, "summary": err.strip().splitlines()[-1:]}
        code, seconds, out, err = rust_tests(ROOT, target)
        keep("tests-rust.txt", err + out)
        record["tests"]["rust"] = {
            "exit": code,
            "seconds_including_build": seconds,
            "summary": [line for line in out.splitlines() if line.startswith("test result")],
        }

        code, seconds, _, err = run(["cargo", "build", "--offline", "--release"], ROOT / "rust", cargo_env(target))
        keep("build-rust-release.txt", err)
        binary = target / "release" / "ep02-authz"
        if code != 0 or not binary.exists():
            print(err, file=sys.stderr)
            print("the Rust build failed: is a Rust toolchain on PATH (RUSTUP_TOOLCHAIN on a host with no default)?", file=sys.stderr)
            return 1
        record["host"]["rust_release_build"] = {"exit": code, "seconds": seconds, "binary_bytes": binary.stat().st_size}

        generated = scratch / "generated.tsv"
        generated.write_text(generate(args.generated, args.seed), encoding="utf-8")
        policy = ROOT / "vectors" / "policy.tsv"
        for name, cases in (("shared cases", ROOT / "vectors" / "cases.tsv"), ("generated", generated)):
            _, py_seconds, py_out, _ = run([sys.executable, "python/authz.py", str(policy), str(cases)], ROOT)
            _, rs_seconds, rs_out, _ = run([str(binary), str(policy), str(cases)], ROOT)
            if name == "shared cases":
                keep("cases-python.txt", py_out)
                keep("cases-rust.txt", rs_out)
            decisions = [line.split("\t")[1] for line in py_out.splitlines()]
            # Times are recorded to show the run, not to compare the languages: no benchmark method.
            record["differential"][name] = {
                "requests": len(py_out.splitlines()),
                "identical": py_out == rs_out,
                "allow": decisions.count("allow"),
                "deny": decisions.count("deny"),
                "python_seconds": py_seconds,
                "rust_seconds": rs_seconds,
            }
        record["differential"]["generated"]["seed"] = args.seed

        for key, mutation in MUTATIONS.items():
            entry = {"what": mutation["what"]}
            for language in ("python", "rust"):
                copy = scratch / f"{key}-{language}"
                shutil.copytree(ROOT, copy, ignore=shutil.ignore_patterns("target", "__pycache__", "antt"))
                source = copy / SOURCE[language]
                text = source.read_text(encoding="utf-8")
                old, new = mutation[language]
                if text.count(old) != 1:
                    raise SystemExit(f"{key} {language}: mutation text found {text.count(old)} times")
                mutated = text.replace(old, new)
                source.write_text(mutated, encoding="utf-8")
                diff = "".join(difflib.unified_diff(
                    text.splitlines(True), mutated.splitlines(True),
                    f"a/{SOURCE[language]}", f"b/{SOURCE[language]}",
                ))
                keep(f"mutation-{key}-{language}.diff", diff)
                if language == "python":
                    compiled = run([sys.executable, "-m", "py_compile", str(source)], copy)[0] == 0
                    code, seconds, out, err = python_tests(copy)
                else:
                    code, seconds, out, err = rust_tests(copy, scratch / f"target-{key}")  # a build folder per mutant: cargo reuses binaries across copies
                    compiled = "error[E" not in err and "could not compile" not in err
                keep(f"mutation-{key}-{language}-tests.txt", err + out)
                entry[language] = {
                    "compiles": compiled,
                    "compiler_warnings": [l.strip() for l in err.splitlines() if l.startswith("warning")],
                    "killed": code != 0,
                    "exit": code,
                    "seconds": seconds,
                    "caught_by": caught_by(out + err),
                }
            entry["same_cases_caught"] = entry["python"]["caught_by"] == entry["rust"]["caught_by"]
            record["mutations"][key] = entry
        if args.antt:
            record["antt"] = antt_checks(args, scratch, keep)
    json.dump(record, sys.stdout, indent=2)
    print()
    ok = (
        record["tests"]["python"]["exit"] == 0
        and record["tests"]["rust"]["exit"] == 0
        and all(d["identical"] for d in record["differential"].values())
        and all(m[lang]["killed"] for m in record["mutations"].values() for lang in ("python", "rust"))
        and all(m["same_cases_caught"] for m in record["mutations"].values())
    )
    if "antt" in record:
        ok = ok and record["antt"]["model"]["exit"] == 0 and record["antt"]["mutant_M1"]["exit"] == 1
        ok = ok and record["antt"].get("kernels", {"exit": 0})["exit"] == 0
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
