# EP02 experiment · one authorization rule, three checks

A minimal file authorization engine, written twice with the same rules (Python and Rust), run on the same inputs and the same tests, broken the same way three times, and a model of its decision rule proved in AnTT, the proof checker that Rattle uses. It is the measured base of episode 2 ([roadmap](../../docs/ep02-roadmap.md)). Results: [`evidence/ep02/2026-12-21-experiment.md`](../../evidence/ep02/2026-12-21-experiment.md).

## The rule

A policy is a list of rules: **effect** (allow or deny), **principal** (a name or `*`), **action** (read, write, delete or `*`) and **path prefix**. For one request (who, which action, which path):

1. An action that is not read, write or delete is denied (`invalid-action`).
2. A path that is not clean is denied (`invalid-path`): it must start with `/`, and no segment may be empty, `.`, `..`, or hold a backslash or a NUL byte.
3. A rule matches when its principal, its action and its prefix cover the request. A prefix covers a path by **whole segments**: `/data/pub` covers `/data/pub/a.csv`, not `/data/public/a.csv`.
4. If any matching rule denies, the answer is deny, citing the first such rule (**deny overrides allow**). Else, if any matching rule allows, allow, citing the first. Else deny (`no-matching-rule`): **deny by default**.

A policy file that breaks the format is refused as a whole, never read in part.

## Files

| Path                                                                                                                           | What                                                                              |
| ------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------- |
| [`vectors/policy.tsv`](vectors/policy.tsv)                                                                                     | the shared policy, 9 rules                                                        |
| [`vectors/cases.tsv`](vectors/cases.tsv)                                                                                       | 32 shared requests with the expected decision and reason                          |
| [`vectors/bad-policies/`](vectors/bad-policies/)                                                                               | 6 policy files that both versions must refuse                                     |
| [`python/authz.py`](python/authz.py), [`python/test_authz.py`](python/test_authz.py)                                           | Python 3, standard library only                                                   |
| [`rust/src/lib.rs`](rust/src/lib.rs), [`rust/src/main.rs`](rust/src/main.rs), [`rust/tests/vectors.rs`](rust/tests/vectors.rs) | Rust 2021, no crate dependency                                                    |
| [`antt/src/Lib.antt`](antt/src/Lib.antt)                                                                                       | the model of the decision rule (step 4) and three proved properties; prelude only |
| [`tools/experiment.py`](tools/experiment.py)                                                                                   | runs everything below and prints one JSON record                                  |

Both versions read the same files and print one line per request, `id<TAB>decision<TAB>reason`. Both test suites read the same vectors, and check the decision and the reason for every case.

## Run it

Needs Python 3 and a Rust toolchain with Cargo; nothing is downloaded. On a host whose rustup has no default toolchain, name one first, for example `export RUSTUP_TOOLCHAIN=nightly-2026-08-15-x86_64-unknown-linux-gnu` (the only one on the maintainer host).

```sh
cd experiments/ep02-file-authz
(cd python && python3 -m unittest -v)          # the shared tests, Python
(cd rust && cargo test --offline)              # the shared tests, Rust
python3 tools/experiment.py                    # tests, differential run, mutations
python3 tools/experiment.py --antt PATH/antt --antt-core PATH/antt-core --out-dir OUT   # adds AnTT, keeps raw output
```

`tools/experiment.py` does four things:

1. **Shared tests** in both languages.
2. **Differential run**: both programs on the 32 shared cases and on 5,000 generated requests (seed 20261221); their outputs must be byte for byte the same.
3. **Mutations**: the same logical change, made to a copy of each version; the shared tests must fail, and on the same cases.
   - **M1** first match wins: a later deny no longer overrides an earlier allow.
   - **M2** raw string prefix: `/data/pub` covers `/data/public`.
   - **M3** `.` and `..` accepted: `/public/../projects` passes the path check.
4. **AnTT** (with `--antt`): the model is checked with no cache, reported, rechecked by AnTT's two kernels (`--antt-core`), then checked again with M1 applied to it, which must be refused.

AnTT is not installed by anything here: it is built from upstream at the pin, as in [Loop 003](../../evidence/antt/README.md). The continuous integration runs steps 1 to 3, not step 4.

## What the proof covers, and what it does not

- **Covers:** a model of step 4, the decision over the effects of the rules that match, in policy order. Three properties are proved for every such list: no matching rule refuses (`default_deny`); a matching deny refuses, whatever allows come first (`deny_overrides`); a permit always rests on a matching allow (`permit_needs_allow`).
- **Does not cover:** the Python or Rust code. Nothing links the model to either program: the correspondence is by reading, and the shared tests are what hold the programs to the rule. Steps 1 to 3 (actions, path parsing, prefix matching) are not modelled, so mutations M2 and M3 have no counterpart in the proof.
- **No Rattle program** was compiled or proved: the Rattle compiler is not on this host ([toolchain audit](../../evidence/ep02/2026-12-21-rattle-toolchain-audit.md)).
- Times in the record show that the run happened; they are not a benchmark (see [Lab 08](../../labs/08-rust-comparison/README.md#comparing-fairly)).
