# Sources

Every source the lab relies on, what it supports, and how it was checked. Upstream sources were read at revision `3237c1496bb7566637d2bacf51c67d8c984d4e56` (2026-12-17) on 2026-12-19, from a read-only shallow clone outside this repository.

## Upstream: Rattle, AnTT, x86 model

| Source                                                                                                                                                                                                        | Supports                                                                                                                 | Checked                               |
| ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------ | ------------------------------------- |
| [Repository root README](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/README.md)                                                                                        | Research preview status, not security audited, the three artifacts, security considerations, open questions              | read                                  |
| [LICENSE](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/LICENSE) and [NOTICE](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/NOTICE) | Apache-2.0, Copyright 2026 Anthropic PBC, third-party notices                                                            | read                                  |
| [rattle/README.md](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/README.md)                                                                                       | Build requirements (4–6 h, 12 cores, 32 GiB, rustup, Bash 4.4, coreutils 8.31), bootstrap stages                         | read the build and bootstrap sections |
| [rattle/docs/GUIDE.md](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md)                                                                               | Crates, Rust dialect, contracts, invariants and models, proofs, axioms, operators, linear types, panics, what is missing | read in full                          |
| [rattle/docs/THREAT_MODEL.md](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md)                                                                 | What a verified build guarantees, the trusted base, machine assumptions                                                  | read the summary sections             |
| [antt/README.md](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/README.md)                                                                                           | AnTT features, inspiration, trusted base, rechecking with the slow kernel                                                | read                                  |
| [antt/docs/primer.md](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/docs/primer.md)                                                                                 | Recommended entry point for AnTT                                                                                         | existence checked; not yet summarised |
| `rattle/.bazelversion`, `antt/rust-toolchain.toml`                                                                                                                                                            | Bazel 9.3.1, Rust nightly-2026-08-15                                                                                     | read                                  |
| `rattle/tests/programs/hello`, `tests/first_programs/README.md`                                                                                                                                               | Lab 01 examples and "safe is not correct"                                                                                | read                                  |

Per-lab upstream links are listed at the end of each [lab README](../labs/README.md).

## Related work

| Source                                                                                           | Use in this lab                                                   | Checked                                                                                     |
| ------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| [Verus guide: the verus! macro](https://verus-lang.github.io/verus/guide/verus_macro_intro.html) | Listed for a later comparison with another verified-Rust approach | reachable (HTTP 200) on 2026-12-19; **not yet read**, nothing on this site is drawn from it |

## Method and tooling

| Source                                                                                                                                                                       | Use                                                              |
| ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------- |
| loop0 method ([LOOP.md](../LOOP.md))                                                                                                                                         | How loops, reports and statuses work                             |
| [WCAG 2.2](https://www.w3.org/TR/WCAG22/)                                                                                                                                    | Accessibility target (AA) for the website, checked with axe-core |
| [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), [Semantic Versioning](https://semver.org/), [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/) | Repository conventions                                           |

## Citation policy

- Short quotations only, marked as quotations, with the upstream file named.
- Paraphrases say "per upstream" or "upstream reports".
- No upstream file is copied into this repository.
- A source that was only checked as reachable is labelled so, and nothing is drawn from it until it is read.
