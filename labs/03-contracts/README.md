# Lab 03 · Contracts

A contract says what a function assumes and what it guarantees. In Rattle, contracts are not comments and not runtime assertions: they are propositions written in AnTT, and the compiler will not accept the code until both sides are proved. This lab teaches you to read and write `requires` and `ensures`, the attributes that promise termination or the absence of panics, and the hidden proof obligations behind everyday operators like `+` and `[]`. You can follow this whole lab without installing anything.

## Status

| Check                               | Status     | Evidence or reason                                                                   |
| ----------------------------------- | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text                         | `outlined` | This page                                                                            |
| Build of a contracted function      | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Open goals recorded for an exercise | `not_run`  | Same reason                                                                          |

## Prerequisites

- [Lab 02 · Types, ownership & memory safety](../02-types-ownership/README.md)

## Learning objectives

After this lab you can:

- Read a Rattle contract aloud in plain English.
- Write `requires` and `ensures` clauses for small functions.
- Explain what `#[total]`, `#[never_panics]` and `#[unconfined]` promise, and what a function with no contract still promises.
- Describe how references are talked about in contracts with `.now`, `.old` and `.new`.
- List the proof obligations created by arithmetic, indexing, shifts and casts.

## Key ideas

**Two sides of a promise.** `requires { P }`: every verified caller must prove `P` before calling; nothing checks it at run time. `ensures { Q }`: `Q` holds whenever the function returns. The function's body must prove `Q`, assuming `P`.

**Contracts speak mathematics.** Inside a clause, a `u8` is a natural number and a `Vec` is a list. Equality is written `≡`, "and" is `×`, "or" is `⊎`, "implies" is `→`. AnTT applies functions without parentheses, so `specs.larger x y` reads like `specs::larger(x, y)`. Clauses cannot call Rattle functions; the vocabulary lives in the crate's `specs/` folder, written in AnTT.

**Attributes promise behaviour.**

| Syntax            | Meaning, per upstream's guide                                                                  |
| ----------------- | ---------------------------------------------------------------------------------------------- |
| No contract       | No undefined behaviour, no IO except through arguments or a static; may panic or never return. |
| `#[never_panics]` | The function does not panic.                                                                   |
| `#[total]`        | Does not panic, and terminates if no thread is starved. Total code does no IO.                 |
| `#[unconfined]`   | May exit and do any IO, such as printing.                                                      |

**References have a before and after.** For `&x`, `x.now` is the value it points to. For `&mut x`, `x.old` is the value before the call and `x.new` the value when the borrow ends.

**Operators need proofs.** Rattle does not check overflow or bounds at run time. Each of these operators creates an obligation instead:

| You write                       | You prove                                                  |
| ------------------------------- | ---------------------------------------------------------- |
| `a + b`, `a - b`, `a * b`, `-a` | It does not overflow.                                      |
| `a / b`, `a % b`                | `b` is not zero and the quotient does not overflow.        |
| `a << n`, `a >> n`              | `n` is not negative and is less than the bit width of `a`. |
| `a[i]`                          | `i` is in bounds.                                          |
| `n as u8`                       | The number fits.                                           |
| Arithmetic on `f32` or `f64`    | The result is not NaN.                                     |

Use methods like `wrapping_add` when you actually want wrapping.

## Where a contract's obligations go

```mermaid
---
title: Who must prove what, for a function with a contract
---
flowchart LR
  caller["Verified caller"] -->|"proves requires P"| fn["Function body"]
  fn -->|"proves ensures Q, assuming P"| ret["Return to caller"]
  ret -->|"may now assume Q"| caller
  fn -.->|"each + / [] / as in the body"| obl["Extra obligations: no overflow, in bounds, fits"]
```

_Scope: one call to one function, following upstream's guide at the pinned revision. Last reviewed: 2026-12-19._ The diagram shows why `requires` costs the caller and `ensures` costs the function, and why a strong `ensures` is valuable to everyone above. Left out: contracts on closures, traits and `async`, and the special limits on heap and stack described in upstream's reference.

## Worked explanation

_Quoted from upstream's GUIDE.md at the pinned revision._

```rust
#[total]
pub fn max(x: u8, y: u8) -> u8
    ensures { result ≡ specs.larger x y }
{
    if x < y { y } else { x }
}
```

Read it aloud: "`max` always terminates without panicking, and its result equals the larger of `x` and `y`." The word `larger` is defined in the crate's `specs/Lib.antt` as `cond (ltb x y) y x`, which is AnTT for `if x < y { y } else { x }`. The contract and the code look alike here; in real crates the spec is usually simpler than the code, which is the point.

A contract on a mutable reference, also from the guide:

_Quoted from upstream's GUIDE.md at the pinned revision._

```rust
pub fn push(&mut self, value: T)
    ensures { self.new ≡ self.old ++ [ value ] }
```

"After the call, the vector is the old one with `value` appended."

Now an exercise-sized contract in the lab's own words:

_Sketch, not compiled or checked._

```rust
#[total]
pub fn clamp(x: u8, lo: u8, hi: u8) -> u8
    requires { lo ≤ hi }
    ensures  { lo ≤ result × result ≤ hi }
{
    if x < lo { lo } else if x > hi { hi } else { x }
}
```

The `requires` moves a responsibility to every caller: they must show `lo ≤ hi`. Is the `ensures` strong enough? It does not say the result equals `x` when `x` is already in range. That gap is exercise 3.

## Exercises

1. **Warm-up.** Read the `max` contract aloud, then write what a caller may assume after `let m = max(a, b);`.
2. **Core.** List every proof obligation in `v[i] + v[i + 1]` where `v: &Vec<u8>` and `i: usize`. Which could a `requires` on the enclosing function discharge?
3. **Core.** Strengthen the `clamp` sketch's `ensures` so that it also pins down the result when `x` is already between `lo` and `hi`. Is a version without `requires` possible? What would it promise when `lo > hi`?
4. **Stretch.** A `main` that uses `println!` must be `#[unconfined]`, so it cannot be `#[total]` or have an `ensures`. Explain why, using the table above.

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- a crate with `max` and a finished `clamp`, its `specs/` and its `proofs/`;
- the command `bazel build` on that crate, and its full output, ending with exit status 0 and listing any axioms used;
- a second run with a deliberately broken `clamp`, showing the open goal the compiler prints.

## Common pitfalls

- **Expecting `requires` to be checked at run time.** It never is; callers prove it.
- **Writing a contract that is true but useless.** `ensures { result ≤ 255 }` on a `u8` says nothing.
- **Forgetting the obligations of ordinary operators.** `a + 1` needs a proof that `a` is not at its maximum.
- **Assuming `usize` is 64 bits.** Upstream says it may be 32 unless the crate declares `#![targets("x86_64-linux")]`.

## Read upstream

All links are pinned to revision `3237c14`.

- [A guide to Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md): contracts; operators need proofs
- [The contract reference](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/compiler/proving/statements/README.md)
- [The `larger` spec](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/separate/a/specs/Lib.antt)
- [Reading a contract: core library notation](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/library/core/README.md)
- [Reference](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/REFERENCE.md)

---

← previous [Lab 02 · Types, ownership & memory safety](../02-types-ownership/README.md) · Index: [all labs](../README.md) · next → [Lab 04 · Proofs](../04-proofs/README.md)
