# EP02 experiment · results (2026-12-21)

**Result: measured.** The same file authorization engine in Python and in Rust gives the same decision and the same reason on 5,032 requests. Three logical mutations, the same in both languages, are each caught by the shared tests, on exactly the same cases in both. A model of the decision rule is proved in AnTT; with the first mutation applied to it, AnTT refuses the proof. No Rattle program was compiled.

Run by the integrator, loop 008, on the maintainer host, with no network call, no paid service and no change to the system. The code is in [`experiments/ep02-file-authz/`](../../experiments/ep02-file-authz/README.md); the raw output of the run is in [`2026-12-21-experiment/`](2026-12-21-experiment/), with every local path replaced by `<scratch>`, `<experiment>` or `<home>`.

## Command

```sh
cd <repository>
PATH=$HOME/.cargo/bin:$PATH RUSTUP_TOOLCHAIN=nightly-2026-08-15-x86_64-unknown-linux-gnu \
  python3 experiments/ep02-file-authz/tools/experiment.py \
  --antt <antt> --antt-core <antt-core> \
  --out-dir evidence/ep02/2026-12-21-experiment > evidence/ep02/2026-12-21-experiment/run.json
```

Exit code 0. `<antt>` and `<antt-core>` are the executables built in Loop 003 at the pin ([build record](../antt/README.md)).

## Versions

| Tool   | Version                                     | Where it comes from                                                                 |
| ------ | ------------------------------------------- | ----------------------------------------------------------------------------------- |
| Python | 3.12.3                                      | the host's own                                                                      |
| Rust   | rustc 1.99.0-nightly (d453bdd8f 2026-08-14) | the only toolchain on the host, installed for the user in Loop 003 for AnTT's build |
| AnTT   | `antt 0.0.0 (build src-84206f36…)`          | built from `anthropics/rattle` at `3237c149…` in Loop 003                           |

## Results, by editorial's slot

The slots are those of editorial's request for episode 2 (`E01` to `E10`, on its branch, unpushed).

| Slot | Result                                                                                                                                                                                                                                                                                                                                                                   | Raw output                                                                                                                                                                                                                       |
| ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| E01  | The rule in four steps: [experiment README](../../experiments/ep02-file-authz/README.md#the-rule). Sources: `python/authz.py` (97 non-blank, non-comment lines, docstrings counted), `rust/src/lib.rs` (118) and `main.rs` (22)                                                                                                                                          | —                                                                                                                                                                                                                                |
| E02  | One policy (9 rules), 32 cases with expected decision and reason, 6 invalid policies, all in `vectors/`, read by both test suites. "Identical" is checked byte for byte on the two programs' outputs: 32 shared cases (10 allow, 22 deny) and 5,000 generated requests (212 allow, 4,788 deny)                                                                           | [`cases-python.txt`](2026-12-21-experiment/cases-python.txt), [`cases-rust.txt`](2026-12-21-experiment/cases-rust.txt), `run.json`                                                                                               |
| E03  | Python: 3 tests (32 cases and 6 policies as sub-tests) pass; `python3 -m unittest`                                                                                                                                                                                                                                                                                       | [`tests-python.txt`](2026-12-21-experiment/tests-python.txt)                                                                                                                                                                     |
| E04  | Rust: `cargo test --offline` builds in **debug** mode, 3 tests pass; the program for the differential run is built with `--release` (481,088 bytes). The release build printed no warning. The engine does no integer arithmetic on input, so overflow does not arise                                                                                                    | [`tests-rust.txt`](2026-12-21-experiment/tests-rust.txt), [`build-rust-release.txt`](2026-12-21-experiment/build-rust-release.txt)                                                                                               |
| E05  | Each mutation is a one-line diff, the same logical change in both languages: `mutation-M1-python.diff`, `mutation-M1-rust.diff`, and so on for M2, M3. **Every mutant compiles and keeps every type right**; no warning appears in the test runs' output (`cargo test -q`): the tests fail on behaviour, not on types                                                    | [`mutation-*.diff`](2026-12-21-experiment/)                                                                                                                                                                                      |
| E06  | Killed in both languages, on the same cases. M1: c07, c08, c11, c15 fail (deny overridden by an earlier allow). M2: c19, c20 (`/data/public`, `/publicity` let through). M3: c23, c24, c31 and the policy `dotdot-prefix.tsv` (paths with `.` or `..` accepted). Every other case passes under each mutant                                                               | [`mutation-*-tests.txt`](2026-12-21-experiment/)                                                                                                                                                                                 |
| E07  | Rattle toolchain: not on the host, cannot be built here: [toolchain audit](2026-12-21-rattle-toolchain-audit.md)                                                                                                                                                                                                                                                         | —                                                                                                                                                                                                                                |
| E08  | AnTT model of step 4 (`antt/src/Lib.antt`): 13 declarations admitted, verdict `accepted`, trust "clean" (no axiom, nothing assumed, no native extension). Rechecked by both kernels, `new` and `proved`: 66 items, `passed`; `deny_overrides` rests on 28 items, no axiom                                                                                                | [`antt-check-model.txt`](2026-12-21-experiment/antt-check-model.txt), [`antt-report-model.json`](2026-12-21-experiment/antt-report-model.json), [`antt-core-both-kernels.txt`](2026-12-21-experiment/antt-core-both-kernels.txt) |
| E09  | M1 applied to the model (`decide (more allow rest) = permit`): exit 1, 12 declarations admitted, 1 refused. The refused one is the proof `deny_overrides`: "TypeMismatch: in `deny_overrides`: expected type `Id Decision (decide (more allow rest)) refuse`, but this has type `Id Decision (no_deny_left rest) refuse`". The mutated `decide` itself still type-checks | [`antt-check-mutant-M1.txt`](2026-12-21-experiment/antt-check-mutant-M1.txt), [`mutation-M1-antt.diff`](2026-12-21-experiment/mutation-M1-antt.diff)                                                                             |
| E10  | Limits below                                                                                                                                                                                                                                                                                                                                                             | —                                                                                                                                                                                                                                |

## Answers to editorial's questions

1. **Do the mutations keep every type right?** Yes, in Python, in Rust and in the AnTT model's `decide`. What fails is behaviour (the tests) or a proof about behaviour (AnTT), not a type.
2. **Debug or release?** Tests in debug, the differential run in release. No overflow can arise in this engine.
3. **Proof about the code or a model?** A model of the decision rule. Nothing links it to the code.
4. **Did any case fail before the mutations?** No: both suites pass on the unmutated code, and the two outputs are identical.
5. **What was not run?** Below.

## Limits

- **The proof is about a model**, written by hand from the code. Nothing checks that the model and the programs agree; the shared tests are what hold the programs to the rule.
- **The model covers step 4 only.** Path parsing and prefix matching, where M2 and M3 live, are not modelled. Only M1 has a counterpart in the proof.
- **No Rattle program**: no Rattle compiler on the host, and no prebuilt one upstream ([audit](2026-12-21-rattle-toolchain-audit.md)). The episode cannot show Rattle compiling or proving this engine.
- **One host, one run of the record.** The run was repeated during development with the same outcome; one development run exposed a bug in the tool itself (cargo reused one mutant's test binary for the others, when they shared a build folder), fixed before this record by giving each mutant its own.
- **Not a benchmark.** Times in `run.json` show the steps ran; the two languages are not compared on speed, as [Lab 08](../../labs/08-rust-comparison/README.md#comparing-fairly) requires.
- **Generated requests** come from one seed and one small vocabulary; they test agreement between the two versions, not correctness, which only the 32 cases with expected answers do.
- **AnTT's verdicts** rest on its trusted base (`antt/README.md` upstream) and on the Loop 003 build; the record was made with `--no-cache`.
