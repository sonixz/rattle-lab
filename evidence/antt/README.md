# AnTT-only build on the maintainer host, 2026-12-19

**Result: measured.** AnTT, the proof assistant behind Rattle, was built from source at the pinned upstream commit on the maintainer host. The run stayed within a 10 GiB memory cap that the system enforced. The built checker accepted one upstream fixture and refused its paradoxical twin, as the fixtures say it must. Both its kernels agreed.

This is **not** the Rattle compiler. The full bootstrap still needs about 32 GiB ([build options](../../docs/build-options.md)) and was not attempted. No WSL setting was changed and nothing was paid for.

## What ran

| Item       | Value                                                                                                                                                |
| ---------- | ---------------------------------------------------------------------------------------------------------------------------------------------------- |
| Upstream   | `anthropics/rattle` at `3237c1496bb7566637d2bacf51c67d8c984d4e56`, folder `antt/`, read-only clone outside this repository                           |
| Host       | x86-64, 12 cores, 15.5 GiB visible to WSL2 (12.4 GiB available at start), 4 GiB swap; Ubuntu 24.04                                                   |
| Rust       | rustup 1.29.4, installed for the user only from the official installer, checksum verified (`dd881cd2…3c13`); no shell profile edited                 |
| Toolchain  | `nightly-2026-08-15` from upstream's `rust-toolchain.toml`: rustc 1.99.0-nightly (d453bdd8f), cargo 1.99.0-nightly ([log](2026-12-19-toolchain.txt)) |
| Command    | `cargo build --release -p antt -p antt-core`, upstream's own command (`antt/README.md`, "Getting started")                                           |
| Memory cap | `systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0`. The cap was first shown to kill a 300 MB process held to 64 MB                     |
| Watchdog   | Every 2 s, it logged the build's memory and the host's available memory. It would stop the build if available memory fell below 1.5 GiB              |

## Results

| Measure                             | Value                                                                                                                                                                                                            |
| ----------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Exit status                         | 0 ([build log tail](2026-12-19-build-log-tail.txt))                                                                                                                                                              |
| Duration                            | Cargo: "21m 58s". The 664 memory samples taken every 2 s agree (about 22 min). The shell's wall clock (`date`) showed 20 min 17 s for the whole script; that gap is unexplained, possibly clock drift under WSL2 |
| Peak memory of the build's cgroup   | 6,271 MiB, page cache included ([samples](2026-12-19-memory-samples.txt)); upstream says "about 9 GiB"                                                                                                           |
| Lowest available memory on the host | 7,502 MiB; the watchdog never fired                                                                                                                                                                              |
| Binaries                            | `antt` (54 MiB) and `antt-core` (6.2 MiB), kept outside the repository                                                                                                                                           |
| `antt --version`                    | `antt 0.0.0 (build src-84206f36…)`                                                                                                                                                                               |

## The checks: one yes, one no

Upstream's fixture `fixtures/reject/core/Russell.core.antt` encodes Russell's paradox and must be refused with `TypeMismatch` in `SET`. Its twin, `fixtures/accept/core/RussellTwin.core.antt`, is the corrected version and must be accepted. Each file's first line pins its verdict. Full output: [checks](2026-12-19-checks.txt).

| Check                                                   | Expected                    | Got                                                                                                     |
| ------------------------------------------------------- | --------------------------- | ------------------------------------------------------------------------------------------------------- |
| `antt check fixtures/accept/core/RussellTwin.core.antt` | accept                      | exit 0, "ok, 3 definition(s)"                                                                           |
| `antt check fixtures/reject/core/Russell.core.antt`     | reject `[TypeMismatch] SET` | exit 1. "TypeMismatch: in the body of `SET`: … has type `Type 1` but is expected to have type `Type 0`" |
| `antt-core --kernel proved --show SET` on the twin      | accept                      | exit 0, "passed"; rests on 0 other items, no axioms, no native code                                     |
| `antt-core --kernel proved --show SET` on the paradox   | refuse                      | exit 1, "the kernel refuses this (TypeMismatch)"                                                        |

The **proved** kernel is upstream's slow kernel, which upstream says was itself verified with Aeneas (`antt/README.md`, "Trusted base"). Both kernels gave the same verdicts.

## What this shows, and what it does not

- **Shows:** a laptop-class host with 15.5 GiB builds AnTT in about 22 minutes, using about 6 GiB. The checker it produced gives the expected verdicts on a pinned pair. These are the first proof checks this lab has run.
- **Does not show:** anything about Rattle programs, the Rattle compiler, the lab's own exercises, or the full fixture suite (`cargo test -p antt --test fixture_gate` was not run). One pair is a smoke test, not a validation.
- **Trust:** these verdicts rest on AnTT's trusted base: the kernel, the Rust toolchain, the cache and the third-party crates (`antt/README.md`).

## How to reproduce

```sh
# in a clone of anthropics/rattle at the pinned commit
cd antt
rustup show active-toolchain        # installs nightly-2026-08-15 from rust-toolchain.toml
systemd-run --user --scope -p MemoryMax=10G -p MemorySwapMax=0 \
  cargo build --release -p antt -p antt-core
export ANTT_CACHE_DIR=$(mktemp -d)
./target/release/antt check fixtures/accept/core/RussellTwin.core.antt   # expect exit 0
./target/release/antt check fixtures/reject/core/Russell.core.antt       # expect exit 1
./target/release/antt-core --kernel proved --show SET fixtures/accept/core/RussellTwin.core.antt
```

To undo the Rust install: `~/.cargo/bin/rustup self uninstall`.
