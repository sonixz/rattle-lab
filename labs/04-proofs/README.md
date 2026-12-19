# Lab 04 · Proofs

Contracts say what must be true; proofs show that it is. In Rattle, the compiler does most of the reasoning about memory itself and hands you a short list of goals: the facts it could not establish alone. Upstream's guide describes proving a function as "like filling in a struct", and this lab takes that literally. You will learn to read goals, use what is known at each point in the code, call tactics, leave holes while you work, and understand why axioms are off by default.

## Status

| Check                             | Status     | Evidence or reason                                                                   |
| --------------------------------- | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text                       | `outlined` | This page                                                                            |
| Proof of `max` checked by AnTT    | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Open goals recorded for exercises | `not_run`  | Same reason                                                                          |

No proof is claimed as verified by this lab.

## Prerequisites

- [Lab 03 · Contracts](../03-contracts/README.md)

## Learning objectives

After this lab you can:

- Explain the relation between a function's goals and the record type the compiler generates.
- Read a short AnTT proof: imports, the `needs` record, `known`, `elim`, a tactic.
- Use holes (`?`) and `prove!` while working.
- Explain loop invariants and measures, and where they go.
- Say what an axiom is, how a crate opts in, and why that matters to a reviewer.

## Key ideas

**Goals are fields.** For each function, the compiler generates a record type, such as `needs.max-needs`, with one field per goal. A proof is a value of that type. Proving a function means providing every field.

**What is known.** Each goal is a function from `known`, the facts available at that point in the code: which way an `if` went, what earlier `prove!` statements established, what callees guaranteed. You build the proof from those facts.

**Tactics search.** A tactic such as `grind_qf` searches for a proof using equalities and arithmetic. A crate can set a default tactic that tries every goal you have not proved yourself.

**Holes are for work in progress.** Writing `?` in a proof makes the build print what is needed there. A finished, verified build cannot contain holes, and proofs cannot add their own axioms.

**Loops need invariants; recursion needs measures.** An invariant is a fact that holds on every iteration. A measure is a number that decreases, which shows termination. Both go in `proofs/Invariants.antt`.

**Axioms are opt-in and visible.** An axiom is assumed without proof. Proofs use none by default. A crate may allow, for example, excluded middle and choice in its Bazel file, every crate that depends on it must list the same axioms, and verification prints each one used.

**Who reads what.** Upstream's threat model says the design lets you trust a program without reading its proofs, given a correct trusted base. You still read the contracts and specifications. That division of labour is what makes AI-written proofs (lab 09) thinkable.

## From goals to a checked proof

```mermaid
---
title: The proving loop for one function
---
flowchart TD
  code["Code with contracts"] --> build["Build: the compiler derives goals"]
  build --> open{"Open goals left?"}
  open -->|no| done["Build passes, axioms listed"]
  open -->|yes| read["Read each goal and what is known"]
  read --> write["Write a proof, a hole, or strengthen an invariant"]
  write --> build
```

_Scope: the workflow described in upstream's guide and its Rattle skill at the pinned revision. Last reviewed: 2026-12-19._ The loop matters because it is how real proofs get written: many short iterations, one goal at a time. Left out: handwritten separation-logic proofs for raw pointers, which upstream calls "much more work" and documents separately.

## Worked explanation

The proof of `max` from lab 03:

_Quoted from upstream's GUIDE.md at the pinned revision._

```text
from RattleGenerated.Prelude use ThisTarget
mod proofs ⦃this_target : ThisTarget⦄ where

use Rattle.a.crate.needs as needs
from std.Logic use inl, inr

pub max {𝓁} : needs.max-needs {𝓁}
max = record { returns = λ known. elim known.if-x-y.branch [ inl way ↦ grind_qf | inr way ↦ grind_qf ] }
```

Line by line, following the guide:

- The first two lines are boilerplate shared by proof files.
- `needs.max-needs` is the generated record type. It has one field, `returns`: the goal that the result meets the `ensures`.
- `λ known. ..` is a closure over the facts available. `known.if-x-y.branch` says which way the `if` went.
- `elim` is like `match`, with one arm per branch. In each arm, `grind_qf` finds the arithmetic proof.

Setting a default tactic, so that easy goals are tried automatically:

_Quoted from upstream's GUIDE.md at the pinned revision._

```text
pub from Rattle.core.specs.Lemmas.Auto use auto as default_tactic
```

Stating a shared fact once in the body with `prove!`:

_Quoted from upstream's GUIDE.md at the pinned revision._

```rust
let (left, right) = (a / 2, b / 2);
prove! { left + right < 256 };
left + right
```

This adds a goal named `prove`; later goals may use it as `known.prove`. It never runs.

## Exercises

1. **Warm-up.** For `max`, how many goals are there and what is each one, in plain English? Why are there two arms in the `elim`?
2. **Core.** For the `prove!` example, which obligation does the `prove!` discharge for the final `left + right`? What must you know about `a` and `b` for it to hold?
3. **Core.** Write, in plain English, an invariant and a measure for a loop that sums the elements of a `Vec<u8>` into a `u32`. What `requires` on the function makes the invariant provable?
4. **Stretch.** Explain why "the proof file exists" is not evidence and "the build passed with these axioms listed" is. What would you check if the axiom list was not empty?

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- a crate with `max`, its spec and its proof, plus one exercise solution;
- the build command and its full output: exit status 0 and the printed axiom list (expected empty);
- a second run with a `?` hole, showing the goal and the known facts the compiler prints;
- the pinned upstream revision.

## Common pitfalls

- **Weakening the contract to make a proof go through.** Upstream's skill says never to, unless asked. In this lab, it counts as a failed exercise.
- **Guessing generated names.** Copy goal names from the build output.
- **Forgetting loop invariants.** Without one, the goals after a loop rarely hold.
- **Treating an incremental `.dev` run as a verdict.** Upstream says only a normal build verifies the whole program.

## Read upstream

All links are pinned to revision `3237c14`.

- [A guide to Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md): proofs; axioms
- [The `max` proof](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/separate/a/proofs/Lib.antt)
- [Loop invariants example](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/vec/app/proofs/Invariants.antt)
- [Proving by hand](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/BY_HAND.md)
- [AnTT primer](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/docs/primer.md)
- [What "accepted" says](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/docs/what-accepted-says.md)

---

← previous [Lab 03 · Contracts](../03-contracts/README.md) · Index: [all labs](../README.md) · next → [Lab 05 · A counter and its invariants](../05-counter-invariants/README.md)
