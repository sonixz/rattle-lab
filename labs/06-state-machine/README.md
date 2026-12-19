# Lab 06 · A verified state machine

Many bugs are illegal transitions: an order shipped before it was paid, a document published without review, a connection used after it was closed. This lab models a small document review workflow and shows two complementary ways Rattle can rule such bugs out: a **specification** of allowed transitions that contracts refer to, and **linear types** that make a consumed state impossible to reuse. This lab is original: no dedicated upstream example was identified for it at the pinned revision, so all code here is the lab's own sketch.

## Status

| Check                                       | Status     | Evidence or reason                                                                   |
| ------------------------------------------- | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text                                 | `outlined` | This page                                                                            |
| Workflow crate built and checked            | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Rejection of an illegal transition recorded | `not_run`  | Same reason                                                                          |

## Prerequisites

- [Lab 05 · A counter and its invariants](../05-counter-invariants/README.md)
- Lab 02 for linear types.

## Learning objectives

After this lab you can:

- Write a transition relation as a specification, separate from the code that performs transitions.
- State "only allowed transitions happen" as a contract on a `step` function.
- Use a linear type so that an old state cannot be used after a transition.
- Explain what the checker guarantees, and what still depends on the specification being right.

## Key ideas

**Separate the rule from the code.** The set of allowed transitions is a specification: a small, readable list that a reviewer can check against the business rule. The code that performs transitions is proved against it. If the code changes, the proof must still go through; if the rule changes, it changes in one place.

**Contracts tie code to the rule.** A `step` function can `require` that the requested transition is allowed and `ensure` that the new state is the requested target. A caller who cannot prove the transition is allowed cannot call it.

**Linearity retires old states.** If each state is a linear value consumed by `step`, the old state cannot be used again: the compiler refuses code that keeps it around (lab 02). Together with the contract, this means "a published document goes back to draft" cannot be expressed by mistake.

**The spec is still trusted.** The checker shows the code follows the rule. It cannot show the rule is what the organisation meant. That is why the transition list should be short enough to review by eye.

## The workflow

```mermaid
---
title: Document review workflow used in this lab
---
stateDiagram-v2
  [*] --> Draft
  Draft --> InReview: submit
  InReview --> Draft: request changes
  InReview --> Approved: approve
  Approved --> Published: publish
  Published --> [*]
```

_Scope: the example workflow invented for this lab. Last reviewed: 2026-12-19._ Five arrows, and every arrow not drawn is illegal: there is no way back from `Published`, and nothing skips review. The diagram is the specification a reviewer should check; the code below must follow it exactly. Left out: who may trigger each transition, which is the subject of [lab 07](../07-access-control/README.md).

## Worked explanation

The specification, in the lab's own AnTT-like notation:

_Sketch, not compiled or checked._

```text
data State = Draft | InReview | Approved | Published

Allowed : State → State → Type
Allowed Draft    InReview   -- submit
Allowed InReview Draft      -- request changes
Allowed InReview Approved   -- approve
Allowed Approved Published  -- publish
```

The code, with a contract that refers to it:

_Sketch, not compiled or checked._

```rust
pub enum State { Draft, InReview, Approved, Published }

pub struct Document {        // linear: no derive(Drop)
    state: State,
    id: u64,
}

impl Document {
    #[total]
    pub fn step(self, to: State) -> Document
        requires { specs.Allowed self.state to }
        ensures  { result.state ≡ to × result.id ≡ self.id }
    {
        let Document { state: _, id } = self;
        Document { state: to, id }
    }
}
```

What each piece does:

- `step` takes `self` by value, so the old document is consumed. Because `Document` is linear, the caller cannot keep a copy of the pre-transition value.
- The `requires` makes every caller prove the transition is in the list. A call `doc.step(State::Draft)` on a published document cannot be proved, so the crate would not build.
- The `ensures` promises that only the state changed and the identity is preserved.

## Exercises

1. **Warm-up.** List every transition the diagram forbids. How many are there, out of the sixteen ordered pairs of states?
2. **Core.** Add an `Archived` state reachable only from `Published`. Change the specification first, then the contract. Did the code of `step` need to change?
3. **Core.** Write a function `publish_now(doc)` that takes a `Draft` document all the way to `Published`. Which calls to `step` does it make, and what must it know about `doc` before each one?
4. **Stretch.** Suppose `Document` derived `Drop`. Describe a bug the compiler would no longer catch, and whether the contract alone still prevents it.

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- the workflow crate (spec, code, proofs) in this repository, adapted to the real syntax;
- the build command and its full output, with exit status 0 and the axiom list;
- a second build with an illegal call, such as returning to `Draft` from `Published`, showing the unprovable goal;
- the pinned upstream revision.

## Common pitfalls

- **Encoding the rule only in the code.** Without a separate spec, there is nothing to review against.
- **A `requires` that is always true.** If `Allowed` accepts everything, the proof is easy and meaningless.
- **Forgetting identity.** An `ensures` that only mentions the state would let `step` swap documents.
- **Letting states be `Drop`.** Then an old state can be silently discarded and a new one built from scratch.

## Read upstream

There is no dedicated upstream example for this lab. The building blocks come from:

- [A guide to Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md): contracts; types are linear unless they implement `Drop`
- [tests/programs/linear](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/tests/programs/linear)
- [AnTT primer](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/antt/docs/primer.md): data types and propositions

---

← previous [Lab 05 · A counter and its invariants](../05-counter-invariants/README.md) · Index: [all labs](../README.md) · next → [Lab 07 · Access control](../07-access-control/README.md)
