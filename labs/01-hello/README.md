# Lab 01 · Hello, Rattle

Your first Rattle program is less about printing "hello" than about learning to read what the toolchain promises when it accepts a program. This lab explains how a crate is laid out, why the Rust dialect lets you start without writing a single proof, and why "it built" and "it is verified" are two different sentences. You will finish able to say exactly what a verdict covers, and what it never covers.

## Status

| Check                          | Status     | Evidence or reason                                                                   |
| ------------------------------ | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text                    | `outlined` | This page                                                                            |
| Build of a hello program       | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Verdict recorded for a program | `not_run`  | Same reason                                                                          |

## Prerequisites

- [Lab 00 · Toolchain & preflight](../00-toolchain/README.md): what the toolchain is and what it costs to build.

## Learning objectives

After this lab you can:

- Describe the folders of a Rattle crate and what goes in each.
- Explain what the Rust dialect changes and why it exists.
- Distinguish a program that is **safe** (no undefined behaviour) from one that is **correct** (does what you meant).
- Explain why a build with proofs skipped carries no guarantee at all.

## Key ideas

**A crate separates code, specifications and proofs.** Upstream's guide gives the layout: `src/` holds the code and its contracts in `.rt` files, `specs/` the definitions that contracts use (written in AnTT), `proofs/` the proofs (also AnTT), `lemmas/` proofs that other crates may import, and a `BUILD.bazel` file with a `rattle_library` or `rattle_binary` rule. To learn what a crate promises, you read its contracts, its `specs/`, what they import and its Bazel file. You do not need to read the proofs: AnTT checks them.

**Building is verifying.** In Rattle, building a crate also verifies it, and the build fails unless every proof checks (apart from modules the Bazel file lists as unproved). A passing build prints nothing about its proofs except the axioms it used.

**The Rust dialect is the on-ramp.** With `#![dialect(Rust)]` at the top of a module, or in a `.rs` file, overflows and out-of-bounds indices panic as in Rust, floats may be NaN, and every type can be dropped. Upstream's dialect README calls it "sugar for ordinary Rattle": programs in it still get ordinary verdicts.

**Safe is not correct.** Upstream's "first programs" are ordinary programs whose only edit is `#![dialect(Rust)]`. Each gets a verdict with no contract and no handwritten proof, and upstream is explicit: that verdict says only that the program is safe. It may still panic, run forever or print anything. Six of those programs do end in a panic.

**Skipping proofs voids the guarantee.** `proved = False` in a rule, or `rattle build --unproved`, skips proofs. Upstream makes no guarantees for such builds, "even for safe code".

## What a build tells you

```mermaid
---
title: What you learn from a Rattle build, by kind of build
---
flowchart TD
  start["You run a build"] --> kind{"Were proofs checked?"}
  kind -->|"no: --unproved or proved = False"| none["No guarantee at all"]
  kind -->|yes| contracts{"Does the code have contracts?"}
  contracts -->|"no, e.g. Rust dialect"| safe["Verdict: safe, no undefined behaviour"]
  contracts -->|yes| correct["Verdict: safe and meets its contracts"]
  safe --> caveat["May still panic, loop or print the wrong thing"]
```

_Scope: the guarantees described in upstream's guide and first-programs README at the pinned revision. Last reviewed: 2026-12-19._ The point of the diagram is the left branch: a binary you can run is not evidence of anything until proofs were checked. It leaves out the trusted base (front end, AnTT, machine model), which applies to every verdict and is covered in [concepts](../../docs/concepts.md).

## Worked explanation

Upstream's own hello program lives in `tests/programs/hello`. It is written in the Rust dialect and writes `hello` to standard output. Its header comment says that its variants "use the modules of `std` that have no proofs, and so get no verdict". In other words, even a three-line program can fall outside what the checker covers, when it relies on library code that has no proofs yet.

The smallest example in upstream's guide is a function that Rattle proves safe with no contract:

_Quoted from upstream's GUIDE.md at the pinned revision._

```rust
fn normalize(word: &str) -> String {
    word.chars()
        .filter(|c| c.is_alphabetic())
        .collect::<String>()
        .to_lowercase()
}
```

It comes from the `word_frequency` first program. Rattle shows it is free of undefined behaviour. It does not show that it lowercases correctly, or anything at all about its output.

A minimal crate for this lab would look like this:

_Sketch, not compiled or checked._

```text
hello/
├── BUILD.bazel        rattle_binary(name = "hello", deps = ["@rattle//library/std"])
└── src/
    └── main.rs        a .rs file is in the Rust dialect with no attribute
```

## Exercises

1. **Warm-up.** Read upstream's `tests/programs/hello/src/main.rt`. In your own words, what does "get no verdict" mean for this program?
2. **Core.** Pick two of upstream's first programs that end in a panic (the README names six). Explain why a verdict of "safe" is still honest for them.
3. **Core.** Write the folder layout of a crate with one function in `src/lib.rt`, one definition in `specs/` and one proof in `proofs/`. Which files would a reviewer need to read to know what the crate promises?
4. **Stretch.** Upstream says the dialect's desugaring is part of the trusted front end. What could go wrong if it had a bug, and which kind of test would catch it?

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- the toolchain revision (the pinned upstream commit) and the preflight of the machine;
- a small hello crate in this repository and the exact build command (for example `bazel build //labs/01-hello:hello` inside a Bazel module that depends on upstream);
- the complete build output, showing which verdict it got or that it got none, and why;
- the program's actual output when run.

## Common pitfalls

- **Treating a successful build of `--unproved` code as evidence.** It is not.
- **Reading "safe" as "correct".** Safety excludes undefined behaviour, not wrong answers or endless loops.
- **Assuming the whole standard library is proved.** Upstream says most of it lacks functional contracts, and some modules have no proofs.
- **Forgetting that panics abort.** There is no unwinding, so destructors do not run on a panic.

## Read upstream

All links are pinned to revision `3237c14`.

- [A guide to Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md): setting up a crate, starting without proofs
- [tests/programs/hello](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/hello)
- [First programs README](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/first_programs/README.md)
- [word_frequency](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/first_programs/word_frequency/src/main.rt)
- [The Rust dialect](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/dialect/README.md)

---

← previous [Lab 00 · Toolchain & preflight](../00-toolchain/README.md) · Index: [all labs](../README.md) · next → [Lab 02 · Types, ownership & memory safety](../02-types-ownership/README.md)
