# Lab 02 · Types, ownership & memory safety

If you know Rust, Rattle's ownership rules will feel familiar: one owner, many readers with `&` or one writer with `&mut`. The surprise is that, in plain Rattle, types are **linear** by default: a value must be used exactly once, and simply letting it fall out of scope is a compile error. This lab explains linear, `Drop` and `Copy` types, what aborting panics change, and why every type in Rattle has a size.

## Status

| Check                                      | Status     | Evidence or reason                                                                   |
| ------------------------------------------ | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text                                | `outlined` | This page                                                                            |
| Build of the linear-type examples          | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Compiler error recorded for a leaked value | `not_run`  | Same reason                                                                          |

## Prerequisites

- [Lab 01 · Hello, Rattle](../01-hello/README.md): crates, the Rust dialect, verdicts.

## Learning objectives

After this lab you can:

- Say which of the three kinds of type a value has, and what happens when it goes out of scope.
- Consume a linear value correctly, and explain why forgetting to is an error.
- Explain why linearity does not rule out every leak.
- Describe what happens on a panic or a stack overflow in Rattle.

## Key ideas

**Three kinds of types.** Upstream's guide distinguishes:

- **Linear** (the default): a value must be consumed exactly once. Letting it go out of scope is an error.
- **`Drop`**: affine, like most Rust types. A value may go out of scope; the compiler drops it, optionally running your destructor.
- **`Copy`**: may go out of scope and be duplicated freely with a `memcpy`. No destructor.

Type parameters are linear by default too, so generic code that drops a `T` needs a `T: Drop` bound.

**Why linear by default?** A linear type turns "you forgot to close it, release it, finish it" into a compile-time error. A handle, a transaction or a protocol step that must be completed can be modelled so that the compiler refuses code that drops it on the floor.

**Linearity is not leak-freedom.** Upstream is careful: safe code can still leave a value in a static or in an `Rc` cycle. Linearity guarantees the value is not silently dropped, not that it is ever cleaned up.

**Panics abort.** There is no unwinding. A panic kills the process with `SIGILL` without running destructors; a stack overflow kills it with `SIGTRAP`. This keeps the semantics simple, and means you should not rely on destructors for clean-up after a panic.

**Every type has a size.** `str`, `[T]` and `dyn Trait` are not types in Rattle. Pointers like `&[T]` and `Box<dyn Trait>` are two-word library structs instead.

## Ownership at a glance

```mermaid
---
title: What happens when a value goes out of scope, by kind of type
---
flowchart LR
  v["A value goes out of scope"] --> k{"What kind of type?"}
  k -->|"linear (default)"| err["Compile error unless it was consumed"]
  k -->|Drop| drop["Dropped, your destructor may run"]
  k -->|Copy| copy["Nothing to do, no destructor"]
  err --> fix["Consume it: a pattern naming all fields, or a consuming method"]
```

_Scope: the three kinds of type described in upstream's guide at the pinned revision. Last reviewed: 2026-12-19._ The linear branch is the one Rust programmers do not expect, and it is the one that catches forgotten clean-up. Left out: borrowing, which works as in Rust, and the borrow checker's path-by-path tracking of loans.

## Worked explanation

Deriving `Drop` gives you Rust's usual behaviour:

_Quoted from upstream's GUIDE.md at the pinned revision._

```rust
#[derive(Drop)]
struct Pause {
    is_over: bool,
}
```

Without that derive, `Pause` would be linear. To consume a linear value, upstream's guide says you can use a pattern that names all of its fields. Here is what that looks like for a linear session type, in the lab's own words:

_Sketch, not compiled or checked._

```rust
struct Session {      // no derive: linear
    id: u64,
    open: bool,
}

fn close(s: Session) -> u64 {
    let Session { id, open } = s;   // consumes every field
    id
}
```

Two more rules follow from the guide. A type with a linear field cannot implement `Drop`, because the compiler drops each field after the destructor runs. And a destructor is written as `fn drop(&mut self) { .. }`.

## Exercises

1. **Warm-up.** Classify five types you use in Rust (for example `u32`, `String`, `File`, `Vec<u8>`, a lock guard) as linear, `Drop` or `Copy` if you were designing them for Rattle. Justify each.
2. **Core.** Take a Rust struct that wraps a resource. Rewrite it as a linear type on paper and list every place a caller must now consume it explicitly.
3. **Core.** Explain, with an example, how a linear value can still leak through an `Rc` cycle.
4. **Stretch.** A panic aborts without running destructors. Design a small program where that matters, and say how you would make the important effect happen before any possible panic.

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- a crate in this repository with a linear type, a function that consumes it and a function that forgets to;
- the build command and its full output, showing that the correct version builds and the faulty one is rejected with the compiler's message;
- the pinned upstream revision and the preflight of the machine.

## Common pitfalls

- **Expecting Rust's affine behaviour.** In plain Rattle, forgetting a value is an error unless the type implements `Drop`.
- **Generic code without `T: Drop`.** Type parameters are linear too.
- **Relying on destructors after a panic.** Panics abort and run no destructor.
- **Writing `&str` and expecting an unsized type.** In Rattle it is a two-word library struct.

## Read upstream

All links are pinned to revision `3237c14`.

- [A guide to Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md): types are linear unless they implement `Drop`; panics abort; every type has a size
- [tests/programs/linear](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/linear)
- [tests/programs/owner](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/owner)
- [Reference](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/REFERENCE.md)

---

← previous [Lab 01 · Hello, Rattle](../01-hello/README.md) · Index: [all labs](../README.md) · next → [Lab 03 · Contracts](../03-contracts/README.md)
