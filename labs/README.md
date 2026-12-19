# The labs

Ten labs take you from "what is in the box?" to an experiment where an AI model writes proofs and a checker judges them. Each lab builds on the ones before it, and each one tells you plainly what has been run in this repository and what has not.

Back to the [project README](../README.md) · How statuses are decided: [methodology](../docs/methodology.md)

## The index

| #   | Lab                                                              | Objectives in one line                                                         | Prerequisites | Status                                       |
| --- | ---------------------------------------------------------------- | ------------------------------------------------------------------------------ | ------------- | -------------------------------------------- |
| 00  | [Toolchain & preflight](00-toolchain/README.md)                  | Know what upstream contains, how it bootstraps, and whether your host is ready | none          | preflight **measured** · bootstrap `not_run` |
| 01  | [Hello, Rattle](01-hello/README.md)                              | Lay out a crate, start in the Rust dialect, read what a verdict promises       | 00            | **outlined** · build `not_run`               |
| 02  | [Types, ownership & memory safety](02-types-ownership/README.md) | Use linear, `Drop` and `Copy` types; borrow; understand aborting panics        | 01            | **outlined** · build `not_run`               |
| 03  | [Contracts](03-contracts/README.md)                              | Write `requires` and `ensures`; see why operators create proof obligations     | 02            | **outlined** · build `not_run`               |
| 04  | [Proofs](04-proofs/README.md)                                    | Read goals, use what is known, call tactics, find holes, handle axioms         | 03            | **outlined** · checker `not_run`             |
| 05  | [A counter and its invariants](05-counter-invariants/README.md)  | State an invariant in a ghost field and a model for contracts                  | 04            | **outlined** · checker `not_run`             |
| 06  | [A verified state machine](06-state-machine/README.md)           | Specify legal transitions and keep consumed states from coming back            | 05            | **outlined** · checker `not_run`             |
| 07  | [Access control](07-access-control/README.md)                    | Write a policy as a specification and review contracts for gaps                | 05            | **outlined** · checker `not_run`             |
| 08  | [Rust, side by side](08-rust-comparison/README.md)               | Compare runtime checks with proof obligations, without unmeasured claims       | 03            | **outlined** · comparison `not_run`          |
| 09  | [An agent experiment](09-agent-experiment/README.md)             | Pre-register an experiment where an AI writes proofs and the checker decides   | 04 (05 helps) | **outlined** · experiment `not_run`          |

As of Loop 001 (2026-12-19), only lab 00's preflight has been run and recorded. No Rattle program has been compiled and no proof has been checked in this repository, because the maintainer host has 15.5 GiB of memory and upstream reports 32 GiB for the bootstrap. See [STATUS.md](../STATUS.md).

## Status legend

| Status     | Meaning                                                                                         |
| ---------- | ----------------------------------------------------------------------------------------------- |
| `measured` | Ran in this lab. The command, its output and the upstream revision are recorded in `evidence/`. |
| `outlined` | The lesson is written. Nothing in it has been executed here yet.                                |
| `planned`  | On the roadmap, not written in depth.                                                           |
| `not_run`  | A check that could not run. The reason is always given, and it is carried to the next loop.     |
| `blocked`  | Cannot go further without a change: a resource, an approval or an upstream fix.                 |

A proof is called **verified** only when its checker ran and accepted it, with the command and the output recorded. No lab carries that word yet.

## How each lab is structured

Every lab README follows the same order, so you always know where to look:

1. **Summary and status table**: what the lab is about, and exactly which of its checks ran.
2. **Prerequisites**: the labs to read first.
3. **Learning objectives**: what you can do after the lab.
4. **Key ideas**: the concepts, explained from scratch.
5. **A diagram**: one Mermaid picture of the lab's central idea, with its scope and what it leaves out.
6. **Worked explanation**: code quoted from upstream (always marked, kept short) or the lab's own sketch (always marked "not compiled or checked").
7. **Exercises**: warm-up, core and stretch.
8. **What "verified" would mean here**: the exact evidence a later loop must record before the lab may say `measured`.
9. **Common pitfalls** and **Read upstream**: links pinned to upstream revision [`3237c14`](../evidence/upstream-pin.md).

## Reading order

```mermaid
---
title: Reading order of the labs
---
flowchart LR
  L00["00 Toolchain"] --> L01["01 Hello"] --> L02["02 Types"] --> L03["03 Contracts"] --> L04["04 Proofs"] --> L05["05 Invariants"]
  L05 --> L06["06 State machine"]
  L05 --> L07["07 Access control"]
  L03 --> L08["08 Rust comparison"]
  L04 --> L09["09 Agent experiment"]
```

_Scope: dependencies between labs. Last reviewed: 2026-12-19._ The spine runs from 00 to 05; after that, the path branches. If you only want to understand the ideas, 03 is a good first stop. Lab 08 needs contracts but not proofs, and lab 09 needs proofs so you can judge what an agent produced.

## Words you will meet

[Concepts](../docs/concepts.md) explains the seven ideas behind every lab, and the [glossary](../docs/glossary.md) defines the vocabulary. [Setup](../docs/setup.md) explains how to run this repository's checks, and [sources](../docs/sources.md) lists everything the lessons rely on.
