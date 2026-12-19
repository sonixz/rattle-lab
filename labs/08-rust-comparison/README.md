# Lab 08 · Rust, side by side

Rattle's syntax, type system, MIR and standard library follow Rust's, by upstream's own account. That makes Rust the natural point of comparison, and a dangerous one: it is easy to repeat performance claims or to compare things that are not comparable. This lab compares the two languages on what can be compared honestly today, the **semantics**: where Rust checks at run time and Rattle asks for a proof, and what changes with linear types and aborting panics. It also sets the rules any future measurement in this lab must follow. This lab has measured nothing, and contains no benchmark numbers of its own.

## Status

| Check                                    | Status     | Evidence or reason                                                                   |
| ---------------------------------------- | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text                              | `outlined` | This page                                                                            |
| Same program built in Rust and in Rattle | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Build-time or run-time measurements      | `not_run`  | Same reason; a method must be published before any number                            |

## Prerequisites

- [Lab 03 · Contracts](../03-contracts/README.md). Proofs (lab 04) help but are not required.
- Working knowledge of Rust.

## Learning objectives

After this lab you can:

- Map Rust's runtime checks to Rattle's proof obligations, operator by operator.
- Explain the differences in drop semantics, panics, generics and sizedness.
- Explain what the Rust dialect gives you when porting Rust code.
- Design a fair comparison, and recognise an unfair one.

## Key ideas

**Same checks, different moment.** In Rust, an overflow in debug builds, an out-of-bounds index or a division by zero panics at run time. In plain Rattle the same operations create proof obligations: the program does not build until you show they cannot happen. In the Rust dialect, they panic as in Rust.

**Semantic differences you will meet.**

| Topic            | Rust                                    | Rattle, per upstream's guide                                        |
| ---------------- | --------------------------------------- | ------------------------------------------------------------------- |
| Overflow, bounds | Panic (or wrap in release for overflow) | Proof obligation; `wrapping_add` and friends when you want wrapping |
| Floats           | NaN allowed                             | Operators must be proved not to produce NaN; `MaybeNan` to allow it |
| Dropping         | Affine: values may be dropped           | Linear by default; `Drop` and `Copy` opt in                         |
| Panics           | Unwind (by default)                     | Abort with `SIGILL`, no destructors                                 |
| Generics         | Monomorphised                           | Monomorphisation optional; verified once for all types              |
| Unsized types    | `str`, `[T]`, `dyn Trait`               | Not types; pointers to them are two-word library structs            |
| `lock()`         | Returns a `Result`                      | No `unwrap()` needed                                                |

**Performance is upstream's claim, not ours.** Upstream states goals (debug builds ten times faster than Rust, under 100 ms from edit to binary incrementally) and reports preliminary results for its demos (for example a verified zlib decompressor and a ray tracer). This lab quotes them as upstream's goals and preliminary reports. It has measured none of them.

## Comparing fairly

```mermaid
---
title: Rules before any comparison number is published in this lab
---
flowchart TD
  q["A question, e.g. how long does a debug build take?"] --> pre["Pre-register: programs, versions, host, commands"]
  pre --> same["Same program semantics in both languages"]
  same --> run["Run several times, keep raw output"]
  run --> pub["Publish method, host preflight and raw data in evidence/"]
  pub --> claim["Only then: a sentence with a number"]
```

_Scope: the method this lab commits to for lab 08. Last reviewed: 2026-12-19._ A comparison is only as good as its method, and the cheapest way to be wrong is to compare a checked Rattle build with an unchecked Rust one, or debug with release. The diagram leaves out statistics, which a later loop will choose and publish with the method.

## Worked explanation

A small Rust function, with its runtime checks marked:

_Sketch, not compiled or checked._

```rust
fn average_of_window(v: &[u32], start: usize, len: usize) -> u32 {
    let mut sum: u32 = 0;
    for i in start..start + len {      // (1) start + len may overflow
        sum += v[i];                   // (2) i may be out of bounds, (3) sum may overflow
    }
    sum / len as u32                   // (4) len may be 0, (5) the cast may truncate
}
```

In Rust, (1) and (3) panic in debug builds and wrap in release; (2) and (4) always panic; (5) silently truncates. In plain Rattle, each of (1) to (5) becomes something to prove:

| Mark | Rattle obligation                       | Who can discharge it                                           |
| ---- | --------------------------------------- | -------------------------------------------------------------- |
| (1)  | `start + len` does not overflow `usize` | a `requires` on the caller                                     |
| (2)  | `i < length v.now` on every iteration   | `requires { start + len ≤ length v.now }` and a loop invariant |
| (3)  | the running sum fits a `u32`            | a bound on elements and `len`, or a wider accumulator          |
| (4)  | `len` is not zero                       | `requires { 0 < len }`                                         |
| (5)  | `len` fits a `u32`                      | a `requires`, or a different signature                         |

Writing these down is the real lesson: Rust's runtime checks are a list of assumptions your callers never had to state.

## Exercises

1. **Warm-up.** Take any 20-line Rust function you wrote. Mark every operation that could panic or wrap.
2. **Core.** For each mark, write the Rattle obligation and say whether a `requires`, a loop invariant or a code change is the best way to discharge it.
3. **Core.** Port the function to the Rust dialect on paper. Which obligations disappear, and what do you lose in exchange?
4. **Stretch.** Write a one-page pre-registration for "debug build time of `average_of_window` in Rust and Rattle": host, versions, commands, number of runs, what is excluded. What would make the comparison unfair?

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- the pre-registered method, committed before the run;
- both programs, in this repository, with their build files;
- the preflight JSON of the host, the exact tool versions and commands;
- the raw output of every run, and only then a summary sentence with numbers;
- for the Rattle side, the build's verdict and axiom list, so that a "build" is known to be a checked one.

## Common pitfalls

- **Repeating upstream's performance figures as facts.** Quote them as upstream's goals or preliminary results.
- **Comparing a checked build with an unchecked one,** or debug with release.
- **Comparing different programs.** A Rattle version with stronger contracts may do more work.
- **Forgetting the dialect.** Porting through the Rust dialect gives a safety verdict, not the same guarantees as plain Rattle.

## Read upstream

All links are pinned to revision `3237c14`.

- [Repository README](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/README.md): goals, demos, acknowledgments to Rust
- [A guide to Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md): the language
- [The Rust dialect](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/dialect/README.md)
- [Related work](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/RELATED_WORK.md)
- [Verified zlib demo](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/examples/zlib/README.md) (upstream's preliminary benchmark)

---

← previous [Lab 07 · Access control](../07-access-control/README.md) · Index: [all labs](../README.md) · next → [Lab 09 · An agent experiment](../09-agent-experiment/README.md)
