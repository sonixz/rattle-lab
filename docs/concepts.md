# Concepts

The seven ideas that come back in every lab, explained from scratch. No background in type theory is assumed. Terms in **bold** are in the [glossary](glossary.md).

Facts about Rattle and AnTT come from upstream's documentation at the [pinned revision](../evidence/upstream-pin.md). Explanations and analogies are this lab's own.

## Contents

- [1. Contracts](#1-contracts)
- [2. Proof obligations](#2-proof-obligations)
- [3. Proofs](#3-proofs)
- [4. Invariants and models](#4-invariants-and-models)
- [5. Linear types](#5-linear-types)
- [6. The trusted base](#the-trusted-base)
- [7. Evidence](#7-evidence)
- [How the pieces fit](#how-the-pieces-fit)

## 1. Contracts

A **contract** says what a function assumes and what it guarantees.

- `requires { P }` — every verified caller must prove `P` before calling. Nothing checks it at run time.
- `ensures { Q }` — `Q` holds whenever the function returns. Inside it, the return value is called `result`.
- Attributes add promises about behaviour: `#[never_panics]`, `#[total]` (no panic, terminates, no IO) and `#[unconfined]` (may do any IO).

Clauses are written in AnTT and never run. They speak about _mathematical_ values: a `u8` is a natural number, a `Vec` is a list. For references, `x.now` is the value behind a `&`; for a `&mut`, `x.old` is the value before the call and `x.new` the value when the borrow ends.

> **Analogy.** A contract is the specification sheet of a part. The checker makes sure the part matches the sheet. Nobody checks that the sheet describes the part you wanted: that is your review.

Labs: [03 Contracts](../labs/03-contracts/README.md).

## 2. Proof obligations

Some operations create a **proof obligation** instead of a run-time check:

| You write                 | You must prove                                     |
| ------------------------- | -------------------------------------------------- |
| `a + b`, `a - b`, `a * b` | it does not overflow                               |
| `a / b`, `a % b`          | `b` is not zero and the quotient does not overflow |
| `a[i]`                    | `i` is in bounds                                   |
| `n as u8`                 | the number fits                                    |
| arithmetic on `f32`/`f64` | the result is not NaN                              |

_Summarised from upstream's GUIDE.md, "Operators need proofs"._

If you want wrapping, say so (`wrapping_add`). The point is that every assumption is either proved or written down.

## 3. Proofs

When a crate is built, the compiler hands AnTT a list of **goals**. In upstream's words, proving a function is like filling in a struct: the compiler generates a record type with one field per goal, and a proof is a value of that type. Inside it you can use what is **known** at that point of the code (for example which branch of an `if` was taken) and call **tactics** that search for proofs.

Proofs cannot contain **holes** or add their own **axioms**. That is what lets a reader trust a program without reading its proofs — but not without reading its contracts.

Labs: [04 Proofs](../labs/04-proofs/README.md).

## 4. Invariants and models

An **invariant** is a fact that verified code keeps true for every value of a type. It lives in a **ghost** field, which exists only in proofs. Code that creates or changes the value must prove the invariant again; code that holds the value may assume it.

A **model** says how contracts see a value: a counter struct can be seen as a plain natural number, so a contract can say `result ≡ 0`.

Labs: [05 Counter invariants](../labs/05-counter-invariants/README.md), [06 State machine](../labs/06-state-machine/README.md).

## 5. Linear types

Rattle has three kinds of types:

- **Linear** (the default): each value must be used exactly once. Letting it go out of scope is an error.
- **Drop**: values may go out of scope, like most Rust types; a destructor may run.
- **Copy**: values may go out of scope and be duplicated freely.

Linearity turns "forgot to close it" into a compile error. It does not rule out every leak.

Labs: [02 Types and ownership](../labs/02-types-ownership/README.md).

## The trusted base

A guarantee is only as strong as what it rests on. Upstream's threat model lists what a verified build trusts, including:

- the **AnTT** kernel, elaborator and cache;
- the **front end** that lowers source to MIR (proofs are about MIR);
- the **definitions**: MIR semantics, the program logic, library contracts;
- the **x86 and Linux models**, which are tested against real systems, not proved;
- the **driver** and the `rattle` **executable** with its bootstrap;
- the **build**: Bazel, rules, caches, SHA-256.

The borrow checker and the proof generator are _not_ trusted, because AnTT checks their output.

```mermaid
---
title: What a verified build rests on
---
flowchart TB
  claim["Guarantee: no undefined behaviour, main's contract holds"]
  claim --> proofs["Checked by AnTT: your proofs, generated proofs, backend proofs"]
  claim --> trusted["Trusted, not proved"]
  trusted --> k["AnTT kernel and cache"]
  trusted --> fe["Front end: source to MIR"]
  trusted --> defs["Definitions and library contracts"]
  trusted --> mach["x86 and Linux models"]
  trusted --> build["Bazel, caches, driver, rattle binary"]
  trusted --> you["Your contracts and specs: you review them"]
```

_Scope: one verified program, per upstream's threat model at the pinned revision. Last reviewed: 2026-12-19._ The left branch is what the checker establishes; the right branch is what you accept on trust. The last box is the one this lab trains: no proof can tell you that a contract says what you meant. Left out: the machine assumptions in detail (no debugger attached, no writes through `/proc`, and others), listed upstream.

## 7. Evidence

In this lab, a result needs three things: the **command**, its **output**, and the **revision** it ran against. Without all three, it is a plan. Statuses: `measured`, `outlined`, `planned`, `not_run`, `blocked`. See [methodology](methodology.md).

## How the pieces fit

```mermaid
---
title: The concepts in the order the labs teach them
---
flowchart LR
  types["Linear types"] --> contracts["Contracts"]
  contracts --> obligations["Proof obligations"]
  obligations --> proofs["Proofs"]
  proofs --> invariants["Invariants and models"]
  invariants --> review["Reviewing specs against the trusted base"]
  evidence["Evidence"] -.-> proofs
  evidence -.-> review
```

_Scope: the curriculum's conceptual order. Last reviewed: 2026-12-19._ Each concept depends on the previous one; evidence (dotted) applies to every result. It leaves out the toolchain itself, covered in [Lab 00](../labs/00-toolchain/README.md).
