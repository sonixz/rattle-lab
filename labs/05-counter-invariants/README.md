# Lab 05 · A counter and its invariants

Some facts should hold for every value of a type, forever: a counter never exceeds its limit, a number stays even, a balance never goes negative. Rattle states such facts as **invariants**, kept in **ghost** fields that exist only in proofs, and lets contracts see a value through a **model**, its mathematical meaning. This lab builds intuition with upstream's `Even` example, then designs a bounded counter, and finally looks at upstream's concurrent counter to see where the same ideas lead.

## Status

| Check                              | Status     | Evidence or reason                                                                   |
| ---------------------------------- | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text                        | `outlined` | This page                                                                            |
| `BoundedCounter` built and checked | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Open goals recorded                | `not_run`  | Same reason                                                                          |

## Prerequisites

- [Lab 04 · Proofs](../04-proofs/README.md)

## Learning objectives

After this lab you can:

- Explain what an invariant is and who pays for it (creators and modifiers) and who benefits (every holder).
- Use a `ghost` field to record an invariant.
- Give a type a model so that contracts can talk about it as a number or a list.
- Design the contracts of a small invariant-carrying type and predict the goals they create.

## Key ideas

**An invariant is a standing promise.** Upstream defines it as a fact that verified code keeps true for every value of a type. Code that creates or modifies a value must prove the invariant; any code that holds the value may assume it.

**Ghost fields carry the promise.** A `ghost` field only exists in proofs. Its type is a proposition, such as `{ n % 2 ≡ 0 }`. It costs nothing at run time because it is never compiled into the program.

**A model is how contracts see you.** Implementing `Model` gives a type a mathematical value for use in contracts. For a counter, the model is naturally a natural number; then a constructor can simply say `ensures { result ≡ 0 }`.

**Invariants move work, they do not remove it.** Every mutating method must re-establish the invariant. The payoff is that readers never need to: a function that receives the value gets the fact for free.

## Who proves what

```mermaid
---
title: An invariant across the life of a value
---
flowchart LR
  new["Constructor"] -->|"proves invariant"| value["Value with ghost invariant"]
  value --> read["Reader: may assume invariant"]
  value --> modify["Mutating method"]
  modify -->|"assumes it before, proves it after"| value
```

_Scope: one type with one invariant, following upstream's guide at the pinned revision. Last reviewed: 2026-12-19._ The diagram shows the asymmetry that makes invariants worth it: proofs are concentrated in the few functions that build or change the value. Left out: invariants on traits, and invariants shared across threads, which upstream's concurrent counter handles with leveled locks.

## Worked explanation

Upstream's guide gives a type whose number is always even:

_Quoted from upstream's GUIDE.md at the pinned revision._

```rust
use std::marker::Model;

#[derive(Drop)]
pub struct Even {
    n: u8,
    ghost even: { n % 2 ≡ 0 },
}

impl Model for Even {
    ghost Value = { ℕ };
    ghost Even = { λ n. n };
}

impl Even {
    #[total]
    pub fn new() -> Even
        ensures { result ≡ 0 }
    {
        Even { n: 0 }
    }
}
```

- `even` is the invariant. `Even { n: 0 }` has to prove `0 % 2 ≡ 0`.
- `Value = { ℕ }` says contracts see an `Even` as a natural number; `λ n. n` computes it from the field.
- That is why `new` can promise `result ≡ 0`. Upstream notes the example leaves two goals that the default tactic proves.

Now a bounded counter in the lab's own words. The syntax mirrors the `Even` example, but this code is ours:

_Sketch, not compiled or checked._

```rust
const LIMIT: u8 = 100;

#[derive(Drop)]
pub struct BoundedCounter {
    n: u8,
    ghost bounded: { n ≤ types.LIMIT },
}

impl BoundedCounter {
    #[total]
    pub fn new() -> BoundedCounter
        ensures { result ≡ 0 }
    { BoundedCounter { n: 0 } }

    #[total]
    pub fn increment(&mut self)
        requires { self.old < types.LIMIT }
        ensures  { self.new ≡ self.old + 1 }
    { self.n = self.n + 1; }
}
```

Expected goals, by reasoning rather than by running: `new` must show `0 ≤ LIMIT`; `increment` must show the addition does not overflow a `u8` and that the new value is still at most `LIMIT`, using the `requires`. A saturating variant would drop the `requires` and promise `self.new ≡ min (self.old + 1) LIMIT` instead.

## Exercises

1. **Warm-up.** For `Even`, write the contract of an `add_two` method. What must it prove about the new field?
2. **Core.** List the goals of `BoundedCounter::increment` in plain English, and name the fact from `known` each one needs.
3. **Core.** Write the saturating `increment` contract and compare who carries the burden: the caller or the method?
4. **Stretch.** Read upstream's `tests/programs/counter/src/main.rt`, where two threads count under a lock and with an atomic, and the result is proved to be 200. Identify one invariant-like fact in its contracts and explain what it protects.

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- the `BoundedCounter` crate (code, `specs/`, `proofs/`) in this repository;
- the build command and its full output, with exit status 0 and the axiom list;
- the goals printed for a version without proofs, to compare with the predictions above;
- the pinned upstream revision.

## Common pitfalls

- **Putting the invariant in a comment.** Only a ghost field is enforced.
- **Making the invariant too weak.** `n ≤ 255` on a `u8` adds nothing.
- **Forgetting every mutating path.** Each one must re-prove the invariant, including constructors you add later.
- **Confusing model and representation.** Contracts talk about the model; the code works on the fields.

## Read upstream

All links are pinned to revision `3237c14`.

- [A guide to Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md): invariants and models
- [tests/programs/counter](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/counter): two threads, a lock and an atomic
- [Its counters module](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/counter/src/counters.rt)
- [Reference](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/REFERENCE.md)

---

← previous [Lab 04 · Proofs](../04-proofs/README.md) · Index: [all labs](../README.md) · next → [Lab 06 · A verified state machine](../06-state-machine/README.md)
