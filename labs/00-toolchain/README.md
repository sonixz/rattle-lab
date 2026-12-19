# Lab 00 · Toolchain & preflight

Before writing a single line of Rattle, you need to know what you are about to install, what it costs to build and what you will have to trust afterwards. This lab walks through the upstream repository, explains how the compiler is bootstrapped from nothing, and gives you a read-only preflight script that tells you in about a second whether your machine meets the prerequisites upstream publishes. It is the only lab with a measured result so far.

## Status

| Check                            | Status     | Evidence or reason                                                                                                                       |
| -------------------------------- | ---------- | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Upstream revision pinned         | `measured` | [evidence/upstream-pin.md](../../evidence/upstream-pin.md), recorded 2026-12-19                                                          |
| Preflight on the maintainer host | `measured` | [text output](../../evidence/preflight/2026-12-19-maintainer-host.txt), [JSON](../../evidence/preflight/2026-12-19-maintainer-host.json) |
| AnTT alone, built from source    | `measured` | [evidence/antt/](../../evidence/antt/README.md), 2026-12-19: about 22 min, 6.1 GiB peak; a fixture pair accepted and refused as expected |
| Full toolchain bootstrap         | `not_run`  | Host has 15.5 GiB of memory; upstream reports 32 GiB. Needs a bigger host and the owner's approval.                                      |
| Lesson text                      | `outlined` | This page                                                                                                                                |

## Prerequisites

None. This is where the path starts. A Linux shell helps for the exercises.

## Learning objectives

After this lab you can:

- Name the three parts of the upstream repository and what each one is for.
- Explain the bootstrap chain, from Cargo to a compiler that rebuilds itself, and why the final binary is still trusted.
- Run the preflight, read its verdict, and tell an upstream requirement from an estimate of this lab.
- Decide, with evidence, whether a full bootstrap on a given machine is worth asking for.

## Key ideas

**Three artefacts, one repository.** Upstream holds `rattle/` (the language: compiler, program logic, standard library, examples), `antt/` (AnTT, the proof assistant in which contracts and proofs are written) and `x86-model/` (a formal model of x86 processors and Linux processes). You will mostly read the first two.

**A compiler written in itself.** The Rattle compiler is written in Rattle. Something else has to compile it the first time, and that something is AnTT, which can run programs as well as check proofs. No prebuilt Rattle binary is needed.

**The cost is real.** Upstream reports that bootstrapping takes four to six hours on 12 cores with 32 GiB of memory, and that a healthy run can stay silent for an hour. Those are upstream's figures, not ours. A failed attempt on an undersized machine wastes an afternoon, which is why the preflight exists.

**Trust does not disappear.** The final `rattle` executable is not itself verified: it statically links AnTT and musl, and it is built without checking proofs. Upstream rechecks the backend's proofs with AnTT alone so the compiler does not vouch for itself, and lists the bootstrap in its trusted base.

## The bootstrap chain

```mermaid
---
title: How the Rattle toolchain is built from source
---
flowchart LR
  rust["Rust toolchain via rustup"] --> cargo["Cargo builds AnTT"]
  cargo --> antt["AnTT runs a small compiler written in AnTT"]
  antt --> first["First Rattle compiler"]
  first --> self["Compiler rebuilds itself several times"]
  self --> match{"Last two O3 builds identical byte for byte?"}
  match -->|yes| out["build/rattle"]
  match -->|no| stop["Stop and investigate"]
```

_Scope: the stages upstream describes in its README at the pinned revision. Last reviewed: 2026-12-19._ The picture shows why the Rust toolchain and AnTT sit at the root of trust: everything after them is produced by them. The byte-for-byte comparison is a consistency check, not a proof that the compiler is correct. Left out: the separate recheck of backend proofs and the rebuild from an existing compiler (about 45 minutes, per upstream).

## Worked explanation: the preflight

The script [`scripts/preflight.sh`](../../scripts/preflight.sh) is read-only. It installs nothing, downloads nothing and writes nothing unless you ask it to.

```sh
bash scripts/preflight.sh                 # human-readable report
bash scripts/preflight.sh --json          # machine-readable report
bash scripts/preflight.sh --json --out my-host.json   # also save it to a file
```

It checks ten things and gives each one `pass`, `warn` or `fail`:

| Check           | Threshold                     | Where the threshold comes from                         |
| --------------- | ----------------------------- | ------------------------------------------------------ |
| `platform`      | Linux on x86_64               | Upstream supports x86-64 Linux only                    |
| `cpu_x86_64_v3` | AVX2, BMI2 and FMA flags      | Upstream's threat model assumes an x86-64-v3 processor |
| `cpu_cores`     | 12 or more (warning only)     | Upstream's reference machine                           |
| `memory`        | 32 GiB or more                | Upstream's bootstrap figure                            |
| `disk_free`     | 20 GiB or more (warning only) | **This lab's estimate**, not an upstream figure        |
| `bash`          | 4.4 or later                  | Upstream build instructions                            |
| `coreutils`     | GNU, 8.31 or later            | Upstream build instructions                            |
| `git`           | present                       | Needed to fetch the pinned revision                    |
| `rustup`        | present                       | Upstream builds AnTT with Cargo through rustup         |
| `bazel`         | present (warning only)        | Upstream pins Bazel 9.3.1; optional for the preflight  |

The verdict is `ready` when nothing fails, `not_ready` otherwise. The script always exits with status 0 when it ran, so you read the verdict from its output.

### The recorded result

On 2026-12-19 the maintainer host (Ubuntu 24.04 under WSL2, 12 cores) gave **`not_ready`**, with two failures and one warning:

- `memory`: **fail**, 15.5 GiB against 32 GiB.
- `rustup`: **fail**, not installed.
- `bazel`: **warn**, not installed.
- Everything else passed: platform, x86-64-v3 flags, 12 cores, 249 GiB free disk, Bash 5.2, coreutils 9.4, git 2.43.0.

The full output is in [`evidence/preflight/2026-12-19-maintainer-host.txt`](../../evidence/preflight/2026-12-19-maintainer-host.txt). Installing rustup would fix one failure; the memory failure needs different hardware. That is why no lab in this repository has compiled Rattle code yet.

## Before you bootstrap

A full bootstrap is a multi-hour job on a machine you may share with others. Treat it like any heavy experiment:

1. **Run the preflight first** and keep its JSON. If memory fails, stop: do not try "just in case".
2. **Get approval** if the machine or the budget is not yours alone. In this lab, a bootstrap is a decision for the owner.
3. **Work outside this repository.** Clone upstream at the pinned revision into a separate folder; never vendor its files here.
4. **Pin the revision** from [evidence/upstream-pin.md](../../evidence/upstream-pin.md), so your result can be compared with others.
5. **Do not share caches** (AnTT's or Bazel's) with people or jobs you do not trust. Upstream warns that a check does not defend against hostile build files or forged caches.
6. **Record everything**: start and end time, the command, the last lines of output, the result in `build/`. Without that, the bootstrap stays `not_run` in this lab.

## Exercises

1. **Warm-up.** Run `bash scripts/preflight.sh`. Which checks fail on your machine? For each one, say whether the threshold is upstream's or this lab's estimate.
2. **Core.** Run it again with `--json --out`, and compare your file with the recorded JSON. Which differences matter for a bootstrap, and which are cosmetic?
3. **Core.** Redraw the bootstrap chain from memory, then mark each box as "checked by a proof" or "trusted". Compare with upstream's `bootstrap/README.md`.
4. **Stretch.** Read upstream's threat model. List three things the `rattle` executable you would build is trusted for, and one thing upstream does to reduce that trust.

## What "verified" would mean here

Lab 00 does not verify proofs; its next milestone is a recorded bootstrap. For the bootstrap to move from `not_run` to `measured`, a later loop must record in `evidence/`:

- a preflight JSON with verdict `ready` from the machine used;
- the exact commands (`(cd ../antt && rustup target add x86_64-unknown-linux-musl)` then `./bootstrap.sh`, as upstream documents them), run in a checkout of the pinned revision;
- the start and end time, and the final lines of output;
- the presence of `build/rattle`, with its SHA-256.

## Common pitfalls

- **Reading upstream figures as guarantees.** Four to six hours on 32 GiB is upstream's report from their machine, not a promise for yours.
- **Confusing "bootstrap succeeded" with "the compiler is correct".** Identical rebuilds show consistency; the trusted base is still the trusted base.
- **Starting on a laptop "to see".** A silent hour is normal, upstream says. You will not know whether it is working or swapping.
- **Mixing caches across trust boundaries.** A shared cache is part of what you trust.

## Read upstream

All links are pinned to revision `3237c14`.

- [Repository README](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/README.md): goals, artefacts, security considerations
- [Rattle README](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/README.md): building from source, bootstrapping
- [Bootstrap README](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bootstrap/README.md): each stage and what it trusts
- [Rechecking proofs](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/bootstrap/recheck/README.md)
- [Threat model](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md)

---

Index: [all labs](../README.md) · next → [Lab 01 · Hello, Rattle](../01-hello/README.md)
